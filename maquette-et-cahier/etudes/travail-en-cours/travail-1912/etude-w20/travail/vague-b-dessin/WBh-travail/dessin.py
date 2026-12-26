"""Dessin du lot WBh : lit chaque copie « avant » et réécrit la page de la maquette (relançable)."""
import re

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-25/'
AV = W + '/travail/vague-b-dessin/avant/WBh/images-module-25__'


def avant(nom):
    with open(AV + nom + '.html', encoding='utf-8') as h:
        return h.read()


def ecrire(nom, t):
    try:
        with open(EC + nom + '.html', encoding='utf-8') as h:
            if h.read() == t:
                return
    except FileNotFoundError:
        pass
    print('écrit', nom)
    with open(EC + nom + '.html', 'w', encoding='utf-8') as h:
        h.write(t)


def rep(t, ancien, neuf, fois=1):
    n = t.count(ancien)
    assert n == fois, (ancien[:90], n, fois)
    return t.replace(ancien, neuf)


def change(t, ligne):
    """Ajoute la ligne « Changé » à la fin de la bande."""
    a = t.index('<ul class="annotation__liste">')
    b = t.index('</ul></aside>', a)
    return t[:b] + '<li><b>Changé</b> · ' + ligne + '</li>' + t[b:]


def ligne_bande(t, debut, neuve):
    """Remplace la seule ligne de la bande qui contient « debut » (neuve : corps de la ligne, sans <li>)."""
    a = t.index('<ul class="annotation__liste">')
    b = t.index('</ul></aside>', a)
    lignes = re.findall(r'<li>.*?</li>', t[a:b], re.S)
    cibles = [x for x in lignes if debut in x]
    assert len(cibles) == 1, (debut, len(cibles))
    return rep(t, cibles[0], '<li>' + neuve + '</li>')


def nouvelle_bande(t, ecran, ajouts):
    a = t.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    b = t.index('</ul></aside>', a)
    corps = '<li><b class="marque marque--nouveau">Nouvel écran</b> · ' + ecran + '</li>'
    corps += ''.join('<li><b>Ajout</b> · ' + x + '</li>' for x in ajouts)
    return t[:a] + corps + t[b:]


def principal(t, dedans):
    """Remplace le contenu de la zone principale."""
    a = t.index('<div class="nouveau-ecran">') + len('<div class="nouveau-ecran">')
    b = t.rindex('</div></main>')
    return t[:a] + dedans + t[b:]


def titre(t, ancien, neuf):
    return rep(t, '<title>' + ancien + '</title>', '<title>' + neuf + '</title>') \
        .replace('image proposée de l’écran « ' + ancien + ' »', 'image proposée de l’écran « ' + neuf + ' »')


def style(t, css):
    return rep(t, '</head>', '<style>' + css + '</style></head>')


def icone(t):
    return re.search(r'<span class="p24-ico">.*?</span>', t[t.index('<main'):], re.S).group(0)


def carte(ico, titre_, corps, sous='', droite=''):
    return ('<section aria-label="' + titre_ + '" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id">' + ico
            + '<div><h2>' + titre_ + '</h2>' + ('<p class="p24-sous">' + sous + '</p>' if sous else '') + '</div></div>' + droite
            + '</div>' + corps + '</section>')


def entete(mob, h1, sous, actions=''):
    return ('<p class="p25-mob">' + mob + '</p><header class="fi-hd"><div class="tt"><h1>' + h1 + '</h1><p class="p21-sous">' + sous
            + '</p></div><div class="acts">' + actions + '</div></header>')


def pile(corps):
    return '<div class="fi-stack"><div class="lx-page"><div class="p24-sec">' + corps + '</div></div></div>'


def tableau(tetes, lignes):
    h = ''.join('<th>' + x + '</th>' for x in tetes)
    c = ''
    for ligne in lignes:
        c += '<tr>' + ''.join('<td data-l="' + tetes[i] + '">' + ('<span>' + v + '</span>' if 'wbh-sl' in v else v) + '</td>'
                             for i, v in enumerate(ligne)) + '</tr>'
    return '<div class="p24-tw"><table class="p24-tab"><thead><tr>' + h + '</tr></thead><tbody>' + c + '</tbody></table></div>'


def champ(lib, val):
    return '<div class="p21-champ"><span class="lib">' + lib + '</span><div class="val">' + val + '</div></div>'


def kv(paires):
    return '<div class="p24-kv">' + ''.join('<div><span>' + a + '</span><b>' + b + '</b></div>' for a, b in paires) + '</div>'


def bouton(texte, sorte='secondaire'):
    return '<a class="bouton bouton--' + sorte + '" href="#">' + texte + '</a>'


def mono(x):
    return '<span class="p24-mono">' + x + '</span>'


def sous_ligne(x):
    return '<span class="wbh-sl">' + x + '</span>'


CSS_SL = '.wbh-sl{display:block;font-size:12.5px;color:var(--tx3);font-weight:400;overflow-wrap:anywhere}'
GARDEES = '« Devis en ligne », « TVA en temps réel », « Charges », « Chiffres clés », « Trésorerie »'
HUIT = ['TVA en temps réel', 'Charges', 'Chiffres clés', 'Trésorerie', 'Stockage', 'Devis en ligne', 'Comptabilité', 'Votre comptable']
ME = 'SAS Mobile Express'
MF = 'SAS Maison Ferrand'

# ------------------------------------------------------------------------------------------------ C1 avoir de PILIQI
t = avant('N25.16-avoir-de-piliqi')
t = rep(t, '<p>Reste dû : 294,00 € TTC</p>', '<p>Reste dû : 306,00 € TTC</p>')
t = rep(t, '<p>Reste dû : 270,00 € TTC</p>', '<p>Reste dû : 282,00 € TTC</p>')
t = rep(t, '<h1>Émettre un avoir de PILIQI</h1><p class="p21-sous">Geste à deux opérateurs</p></div><div class="acts"></div>',
        '<h1>Émettre un avoir de PILIQI</h1><p class="p21-sous">Geste à deux opérateurs</p></div><div class="acts">'
        + bouton('Avoir d’une commission remboursée') + '</div>')
t = change(t, 'Fiche et factures d’une société vues par l’éditeur (administration-de-l-editeur.md l. 46).')
ecrire('N25.16-avoir-de-piliqi', t)

# ------------------------------------------------------------------------------------------------ C2 facture de PILIQI
t = avant('N25.16-facture-de-piliqi')
t = rep(t, '<b>294,00 € TTC</b>', '<b>306,00 € TTC</b>')
t = rep(t, '<b>Avoir 000011 du 22/11/2027 · reste dû 270,00 € TTC</b>', '<b>Avoir 000011 du 22/11/2027 · reste dû 282,00 € TTC</b>')
t = change(t, 'Fiche et factures d’une société vues par l’éditeur (administration-de-l-editeur.md l. 46).')
ecrire('N25.16-facture-de-piliqi', t)

# ------------------------------------------------------------------------------------------------ C3 virement reçu
t = avant('N25.16-virement-recu')
t = rep(t, '<div class="val">270,00 €</div>', '<div class="val">282,00 €</div>')
t = change(t, 'Fiche et factures d’une société vues par l’éditeur (administration-de-l-editeur.md l. 46).')
ecrire('N25.16-virement-recu', t)

# ------------------------------------------------------------------------------------------------ C4 vue du mois
t = avant('N25.16-vue-du-mois')
ONGLETS_F = ('<div class="cx-tabs p21-t" role="tablist"><button aria-selected="true" class="on" role="tab" type="button">Factures et avoirs</button>'
             '<button aria-selected="false" class="" role="tab" type="button">Commissions</button></div>')
t = rep(t, '<div class="p24-sec"><div class="p25-chiffres">', '<div class="p24-sec">' + ONGLETS_F + '<div class="p25-chiffres">')
t = rep(t, '308,12 € TTC</td>', '320,12 € TTC</td>')
t = rep(t, '294,00 € TTC</td>', '306,00 € TTC</td>')
t = rep(t, '199,70 € TTC</td>', '211,70 € TTC</td>')
a = t.index('<tr><td data-l="Facture"><span class="p24-mono">C3K7PW5N9QTX2D8H-000012</span>')
b = t.index('</tr>', a) + 5
ligne_modele = t[a:b]
t = t[:a] + t[b:]


def ligne_commissions(numero, societe, total):
    x = rep(ligne_modele, '<span class="p24-mono">C3K7PW5N9QTX2D8H-000012</span>',
            '<span><span class="p24-mono">' + numero + '</span>' + sous_ligne('Commissions de novembre 2027') + '</span>')
    x = rep(x, 'SAS Cabinet Exemple', societe)
    return rep(x, '103,20 € TTC', total)


a = t.index('<tbody>') + len('<tbody>')
t = t[:a] + ligne_commissions('K7Q2XD9M4PTH8WRC-000013', ME, '12,54 € TTC') \
    + ligne_commissions('R2H7KD5W9CL4P8NA-000012', MF, '5,50 € TTC') + t[a:]
t = rep(t, '(abonnements-formules.md l. 53, l. 58)', '(abonnements-formules.md l. 53 ; abonnements.md l. 51)')
t = style(t, CSS_SL)
t = change(t, 'Factures de PILIQI de l’éditeur : vue du mois (commission-paiement-en-ligne.md l. 32).')
ecrire('N25.16-vue-du-mois', t)

# ------------------------------------------------------------------------------------------------ C5 statistiques
t = avant('N25.18-statistiques-jour')
ico = icone(t)
prises = {'TVA en temps réel': '118', 'Charges': '156', 'Chiffres clés': '64', 'Trésorerie': '41', 'Stockage': '73',
          'Devis en ligne': '109', 'Comptabilité': '88', 'Votre comptable': '57'}
bloc = carte(ico, 'Fonctions prises', tableau(['Fonction', 'Sociétés'], [[f, prises[f]] for f in HUIT]),
             'Au 03/12/2027 · entreprises qui ont pris chacune des huit fonctions.')
bloc += carte(ico, 'Place et commissions', '<p class="wbh-l">Place utilisée par toutes les sociétés : 146,3 Go</p>'
              '<p class="wbh-l">Commissions de novembre 2027, toutes les sociétés : 82 paiements, 18,04 € retenus par Stripe</p>')
a = t.index('<div class="p24-note">', t.index('aria-label="Factures par jour"'))
t = t[:a] + bloc + t[a:]
t = rep(t, 'Aucun montant, aucune société : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous les établissements ; un nombre inférieur à 10 s’affiche « moins de 10 ».',
        'Aucune société nommée : la page compte, pour les seuls jours affichés, les tickets, factures et avoirs de tous les établissements, sans aucun montant de leurs ventes, et additionne la place utilisée par toutes les sociétés et les commissions de chaque mois ; un nombre inférieur à 10 s’affiche « moins de 10 ».')
t = rep(t, 'aucun montant, aucune société (administration-de-l-editeur.md l. 66 ; administration-de-l-editeur.md l. 90)',
        'aucune société nommée ; la place utilisée par toutes les sociétés et le total des commissions de chaque mois, additionnés (administration-de-l-editeur.md l. 69)')
t = rep(t, 'n’appelle pas le serveur (administration-de-l-editeur.md l. 66)', 'n’appelle pas le serveur (administration-de-l-editeur.md l. 69)')
t = rep(t, 'sa lecture s’inscrit au journal de l’éditeur (administration-de-l-editeur.md l. 66)',
        'sa lecture s’inscrit au journal de l’éditeur (administration-de-l-editeur.md l. 69)')
t = style(t, '.wbh-l{margin:8px 0 0;font-weight:600}')
t = change(t, 'Statistiques de l’éditeur (abonnements-formules.md l. 19 ; administration-de-l-editeur.md l. 69).')
ecrire('N25.18-statistiques-jour', t)

# ------------------------------------------------------------------------------------------------ Forfait propre : textes communs
NOTE_LECTURE = ('Seule cette société lit ce forfait propre : la page publique, « Changer vos fonctions et vos options » et la '
                'facturation des autres sociétés ne le lisent jamais ; il porte l’identifiant de cette société.')
AVANT_PUBLIC = ('<p>Forfait public : au plus 480 factures en plus par mois (500 par mois) ; chaque facture au-delà, 0,30 € HT ; '
                'commission, 0,22 € TTC par paiement réussi par un lien.</p>')
APRES_PROPRE = ('<p>Forfait propre : fonctions gardées, 800 factures par mois comprises, 190,00 € HT par mois, à partir du '
                '01/01/2028 ; chaque facture au-delà de 800, 0,25 € HT ; établissement en plus, 20,00 € HT ; compte en plus, 5,00 € HT.</p>'
                '<p>Commission : 0 € TTC par paiement réussi par un lien, somme que Stripe retient.</p>'
                '<p>Place comprise des documents déposés : 5 Go.</p>')
PLAFOND = 'Celui du devis n° 2027-0412'
JOURNAL = 'Auteur « L’éditeur » · « Forfait propre écrit »'
SIEN = 'Son forfait propre, daté, lisible dans l’espace de sa société seulement'


def apres_avant(t):
    a = t.index('<div class="p25-ap">')
    b = t.index('</section>', a)
    return t[:a] + '<div class="p25-ap"><div><h4>Avant</h4>' + AVANT_PUBLIC + '</div><div class="apres"><h4>Après</h4>' + APRES_PROPRE + '</div></div>' + t[b:]


def societe_et_note(t):
    t = rep(t, 'Auteur « L’éditeur » · « Formule propre écrite »', JOURNAL)
    t = rep(t, 'Sa formule propre, datée, lisible dans l’espace de sa société seulement', SIEN)
    return rep(t, 'Seule cette société lit cette formule : la page publique, « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais ; elle porte l’identifiant de cette société.', NOTE_LECTURE)


# ------------------------------------------------------------------------------------------------ C6 écrire un forfait propre
t = avant('N25.21-ecrire-formule-propre')
t = titre(t, 'Écrire une formule propre à une société', 'Écrire un forfait propre à une société')
t = rep(t, '<h1>Écrire une formule propre</h1>', '<h1>Écrire un forfait propre</h1>')
t = rep(t, '<section aria-label="Écrire une formule propre"', '<section aria-label="Écrire un forfait propre"')
t = rep(t, '<h2>Formule propre</h2>', '<h2>Forfait propre</h2>')
cases = '<div class="wbh-cases">' + ''.join(
    '<label><input type="checkbox"' + (' checked=""' if f in ('Devis en ligne', 'TVA en temps réel', 'Charges', 'Chiffres clés', 'Trésorerie') else '')
    + '/> ' + f + '</label>' for f in HUIT) + '</div><span class="wbh-sl">Celles de la société sont cochées d’office : il les garde.</span>'
t = rep(t, champ('Formule de base de la société', 'Étendue · chaque mois'), champ('Fonctions comprises', cases))
t = rep(t, '(plus de 510 par mois, soit plus de 490 en plus des 20 comprises)', '(plus de 500 par mois, soit plus de 480 en plus des 20 comprises)')
t = rep(t, champ('Prix mensuel HT de la formule', '190,00 €'), champ('Prix mensuel HT du forfait propre', '190,00 €') + champ('Plafond mensuel HT du devis', PLAFOND))
t = rep(t, champ('Établissements compris', '1') + champ('Comptes compris', '3'), '')
t = rep(t, champ('Fonctions', 'Celles de l’Étendue'),
        champ('Place comprise des documents déposés', '5 Go')
        + champ('Commission', '0 € TTC par paiement réussi par un lien (somme que Stripe retient)')
        + champ('Paiement', 'Chaque mois'))
t = apres_avant(t)
t = societe_et_note(t)
t = rep(t, 'Une formule déjà écrite ne se modifie jamais : un changement est une nouvelle formule datée.',
        'Un forfait propre déjà écrit ne se modifie jamais : un changement est un nouveau forfait daté.')
t = style(t, CSS_SL + '.wbh-cases{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:8px 14px}.wbh-cases label{display:flex;align-items:center;gap:8px}')
t = ligne_bande(t, 'Nouvel écran', '<b class="marque marque--nouveau">Nouvel écran</b> · Écrire un forfait propre à une société : fonctions gardées, nombre de factures par mois du devis, prix, plafond, place comprise, commission, date d’effet, justification, pièce, aperçu, puis « Préparer ».') \
    if False else t
t = re.sub(r'(<li><b class="marque marque--nouveau">Nouvel écran</b> · ).*?(</li>)', lambda m: m.group(1) + 'Écrire un forfait propre à une société : fonctions gardées, nombre de factures par mois du devis, prix, plafond, place comprise, commission, date d’effet, justification, pièce, aperçu, puis « Préparer ».' + m.group(2), t, count=1)
t = ligne_bande(t, '<b>Ajout</b> · au-delà de 490 factures', '<b>Ajout</b> · au-delà de 480 factures en plus par mois (plus de 500 par mois), le devis accepté devient un forfait daté propre à la société, écrit par deux opérateurs (abonnements-formules.md l. 34 ; abonnements-formules.md l. 33).')
t = ligne_bande(t, 'une formule datée a son prix', '<b>Ajout</b> · le forfait propre part du forfait et des fonctions de la société, qu’il garde, et fixe, datés, son prix mensuel HT, son plafond, ses factures comprises par mois, sa place comprise, le prix de la facture au-delà, ceux des options et celui de la commission, 0 € compris ; c’est ce que le formulaire demande, avec la date d’effet (administration-de-l-editeur.md l. 32).')
t = ligne_bande(t, 'la page publique, l’écran', '<b>Ajout</b> · la page publique, l’écran « Changer vos fonctions et vos options » d’une autre société et la facturation des autres sociétés ne lisent jamais ce forfait propre, qui porte l’identifiant de cette société (administration-de-l-editeur.md l. 32 ; abonnements-formules.md l. 34).')
t = ligne_bande(t, 'un changement d’une formule écrite', '<b>Ajout</b> · un changement d’un forfait propre écrit est un nouveau forfait daté, jamais un forfait modifié (administration-de-l-editeur.md l. 32).')
t = rep(t, 'la date d’effet 01/01/2028 (la règle de « Changement de prix » n’est pas appliquée : elle ne dit pas si elle vaut pour une formule propre).',
        'la date d’effet 01/01/2028 (celle que dit le devis accepté ; administration-de-l-editeur.md l. 32) ; le plafond du devis se dit sans montant.')
t = change(t, 'Forfait propre écrit par l’éditeur (geste à deux) (administration-de-l-editeur.md l. 32).')
ecrire('N25.21-ecrire-formule-propre', t)

# ------------------------------------------------------------------------------------------------ C7 fiche, forfait propre en vigueur
t = avant('N25.21-fiche-abonnement-formule-propre-en-vigueur')
t = titre(t, 'Fiche d’une société : Abonnement, formule propre en vigueur', 'Fiche d’une société : Abonnement, forfait propre en vigueur')
t = rep(t, '<div><span>Formule</span><b>Étendue · propre à cette société</b></div>',
        '<div><span>Forfait</span><b>Forfait propre · propre à cette société</b></div><div><span>Fonctions</span><b>' + GARDEES + '</b></div>')
t = rep(t, '<b>9, dont 3 compris</b>', '<b>9, dont 1 compris</b>')
t = rep(t, '<b>800, comprises dans la formule propre</b>', '<b>800, comprises dans le forfait propre</b>')
a = t.index('<section aria-label="Formule propre"')
b = t.index('<div class="p24-note">', a)
bloc = t[a:b]
bloc = rep(bloc, 'aria-label="Formule propre"', 'aria-label="Forfait propre"')
bloc = rep(bloc, '<h2>Formule propre</h2></div></div></div><span class="pastille pastille--ok"><span class="pastille__point"></span>En vigueur</span></div>',
           '<h2>Forfait propre · En vigueur</h2></div></div></div></div>') if False else bloc
bloc = re.sub(r'<h2>Formule propre</h2>(.*?)<span class="pastille pastille--ok"><span class="pastille__point"></span>En vigueur</span>',
              lambda m: '<h2>Forfait propre · En vigueur</h2>' + m.group(1), bloc, count=1, flags=re.S)
a2 = bloc.index('<div class="p24-kv">')
bloc = bloc[:a2] + kv([('En vigueur depuis', '01/01/2028'), ('Fonctions gardées', GARDEES), ('Factures comprises par mois', '800'),
                       ('Plafond du devis', PLAFOND), ('Place comprise des documents déposés :', '5 Go'),
                       ('Commission', 'Le forfait propre fixe le prix de la commission de chaque paiement en ligne'),
                       ('Écrit le', '03/12/2027 · préparé par Opérateur A, approuvé par Opérateur B'),
                       ('Pièce', 'devis-2027-0412-accepte.pdf')])
t = t[:a] + bloc + t[b:]
t = rep(t, 'Une formule propre ne se modifie jamais : un changement est une nouvelle formule datée, un retrait remet la formule publique.',
        'Un forfait propre ne se modifie jamais : un changement est un nouveau forfait daté, un retrait remet le forfait public.')
t = rep(t, '<div>Cette fiche ne montre aucun prix ni le nombre de factures d’un mois : les prix de la formule se lisent dans le geste approuvé. Seule cette société lit cette formule : la page publique, « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais ; elle porte l’identifiant de cette société.</div>',
        '<div>Cette fiche ne montre aucun prix ni le nombre de factures d’un mois : les prix du forfait propre se lisent dans le geste approuvé et dans « Factures de PILIQI ». ' + NOTE_LECTURE + '</div>')
t = re.sub(r'(<li><b class="marque marque--nouveau">Nouvel écran</b> · ).*?(</li>)', lambda m: m.group(1) + 'Fiche d’une société, onglet « Abonnement », après l’approbation : le forfait propre en vigueur, daté, avec ses nombres et les gestes pour le changer ou le retirer.' + m.group(2), t, count=1)
t = ligne_bande(t, 'à l’état « En vigueur »', '<b>Ajout</b> · bloc « Forfait propre · En vigueur » : fonctions gardées nommées une à une, date d’entrée en vigueur, factures comprises par mois, plafond du devis, place comprise, commission dite sans prix, pièce ; l’abonnement suit chaque jour le forfait propre en vigueur (administration-de-l-editeur.md l. 32 ; administration-de-l-editeur.md l. 97).')
t = ligne_bande(t, '« Préparer un changement » et', '<b>Ajout</b> · « Préparer un changement » et « Préparer le retrait » : chacun est un geste à deux opérateurs ; un changement est un nouveau forfait daté, jamais un forfait modifié (administration-de-l-editeur.md l. 30, « Gestes à deux personnes » ; administration-de-l-editeur.md l. 32).')
t = ligne_bande(t, 'la fiche ne montre aucun prix', '<b>Ajout</b> · la fiche ne montre aucun prix ni le nombre de factures d’un mois ; les prix du forfait propre se lisent dans le geste approuvé et dans « Factures de PILIQI » (administration-de-l-editeur.md l. 32 ; administration-de-l-editeur.md l. 46).')
t = ligne_bande(t, 'ne se lit que dans l’espace de sa société et dans la fiche', '<b>Ajout</b> · le forfait propre ne se lit que dans l’espace de sa société et dans la fiche de l’éditeur ; la page publique et la facturation des autres sociétés ne le lisent jamais (administration-de-l-editeur.md l. 32).')
t = ligne_bande(t, 'Texte d’exemple', '<b>Texte d’exemple</b> · Textes d’exemple, la règle ne les fixe pas : « Forfait propre · En vigueur », la note sur le changement et le retrait, « Voir le geste approuvé », « propre à cette société » ; au retrait, la société garde ses fonctions, au forfait public et aux prix du jour (administration-de-l-editeur.md l. 32).')
t = change(t, 'Fiche de l’abonnement d’une société vue par l’éditeur : forfait propre sans prix (administration-de-l-editeur.md l. 32).')
ecrire('N25.21-fiche-abonnement-formule-propre-en-vigueur', t)

# ------------------------------------------------------------------------------------------------ C8 fiche, sans forfait propre
t = avant('N25.21-fiche-abonnement-sans-formule-propre')
t = titre(t, 'Fiche d’une société : Abonnement, sans formule propre', 'Fiche d’une société : Abonnement, sans forfait propre')
t = rep(t, '<div><span>Formule</span><b>Étendue · chaque mois</b></div>',
        '<div><span>Forfait</span><b>Forfait et fonctions · chaque mois</b></div><div><span>Fonctions</span><b>' + GARDEES + '</b></div>')
t = rep(t, '<b>9, dont 3 compris</b>', '<b>9, dont 1 compris</b>')
t = rep(t, '<b>510, dont 20 comprises</b>', '<b>500, dont 20 comprises</b>')
t = rep(t, 'aria-label="Formule propre"', 'aria-label="Forfait propre"')
t = rep(t, '<h2>Formule propre</h2>', '<h2>Forfait propre</h2>')
t = rep(t, '<span class="pastille__point"></span>Aucune</span>', '<span class="pastille__point"></span>Aucun</span>')
t = rep(t, 'Aucune formule propre. La société garde sa formule publique : au plus 490 factures en plus par mois (510 par mois), chaque facture au-delà comptée au prix de l’option.',
        'Forfait propre : aucun. La société garde le forfait public : au plus 480 factures en plus par mois (500 par mois), chaque facture au-delà comptée à son prix public.')
t = rep(t, 'Une formule propre s’écrit quand la société a accepté un devis au-delà de 490 factures en plus par mois (message « Devis pour plus de 510 factures par mois »). Deux opérateurs l’écrivent : l’un la prépare, l’autre l’approuve.',
        'Un forfait propre s’écrit quand la société a accepté un devis au-delà de 480 factures en plus par mois (message « Devis pour plus de 500 factures par mois »). Deux opérateurs l’écrivent : l’un le prépare, l’autre l’approuve.')
t = rep(t, '>Écrire une formule propre</a>', '>Écrire un forfait propre</a>')
t = re.sub(r'(<li><b class="marque marque--nouveau">Nouvel écran</b> · ).*?(</li>)', lambda m: m.group(1) + 'Fiche d’une société, état « Validée », onglet « Abonnement », avec le bloc « Forfait propre » : aucun encore, et le bouton pour en écrire un.' + m.group(2), t, count=1)
t = ligne_bande(t, 'à l’état « Aucune »', '<b>Ajout</b> · bloc « Forfait propre » à l’état « Aucun » : la société garde le forfait public, au plus 480 factures en plus par mois (500 par mois), chaque facture au-delà comptée à son prix public, tant que le devis n’est pas devenu un forfait propre (abonnements-formules.md l. 34).')
t = ligne_bande(t, 'bouton « Écrire une formule propre »', '<b>Ajout</b> · bouton « Écrire un forfait propre » : un geste à deux opérateurs, que l’« Opérateur » et l’« Administrateur de l’éditeur » peuvent préparer ; un compte limité à l’approbation ne lit que le geste et ce qu’il touche, pas cette fiche (administration-de-l-editeur.md l. 22, « Deux rôles » ; administration-de-l-editeur.md l. 30, « Gestes à deux personnes » ; administration-de-l-editeur.md l. 34, « L’éditeur a toujours deux personnes »).')
t = ligne_bande(t, 'la fiche montre la formule', '<b>Ajout</b> · la fiche montre le forfait, les fonctions prises, les établissements, les comptes et le nombre de factures choisis, jamais le nombre de factures d’un mois ni un montant (administration-de-l-editeur.md l. 97, « De l’abonnement d’une société »).')
t = ligne_bande(t, 'ne se lit que dans l’espace de sa société et dans la fiche', '<b>Ajout</b> · le forfait propre ne se lit que dans l’espace de sa société et dans la fiche de l’éditeur (administration-de-l-editeur.md l. 32).')
t = ligne_bande(t, 'Texte d’exemple', '<b>Texte d’exemple</b> · Textes d’exemple, la règle ne les fixe pas : « Forfait propre : aucun. », « Un forfait propre s’écrit quand la société a accepté un devis… », « Écrire un forfait propre », « Opérateur A / Opérateur B » (la règle ne fixe que le sujet « Devis pour plus de 500 factures par mois »).')
t = change(t, 'Fiche de l’abonnement d’une société vue par l’éditeur : forfait propre sans prix (administration-de-l-editeur.md l. 32).')
ecrire('N25.21-fiche-abonnement-sans-formule-propre', t)


# ------------------------------------------------------------------------------------------------ C9 et C10 le geste
def geste(t):
    t = rep(t, '<h1>Écrire une formule propre</h1>', '<h1>Écrire un forfait propre</h1>')
    t = rep(t, '<b>Écrire une formule propre à une société</b>', '<b>Écrire un forfait propre à une société</b>')
    t = rep(t, champ('Formule de base', 'Étendue · chaque mois'), champ('Fonctions comprises', GARDEES))
    t = rep(t, champ('Prix mensuel HT de la formule', '190,00 €'), champ('Prix mensuel HT du forfait propre', '190,00 €') + champ('Plafond mensuel HT du devis', PLAFOND))
    t = rep(t, champ('Établissements compris', '1') + champ('Comptes compris', '3'), '')
    t = rep(t, champ('Date d’effet', '01/01/2028'),
            champ('Place comprise des documents déposés', '5 Go')
            + champ('Commission', '0 € TTC par paiement réussi par un lien (somme que Stripe retient)')
            + champ('Paiement', 'Chaque mois')
            + champ('Date d’effet', '01/01/2028'))
    t = apres_avant(t)
    return societe_et_note(t)


t = avant('N25.21-geste-formule-propre-en-attente')
t = titre(t, 'Geste à deux : formule propre, en attente, vu par le second opérateur', 'Geste à deux : forfait propre, en attente, vu par le second opérateur')
t = geste(t)
t = rep(t, '<b>En attente de votre approbation.</b>', '<b>Forfait propre en attente d’approbation.</b>')
t = re.sub(r'(<li><b class="marque marque--nouveau">Nouvel écran</b> · ).*?(</li>)', lambda m: m.group(1) + 'Le second opérateur relit le geste « Écrire un forfait propre à une société », son aperçu et ce que verra la société, puis choisit « Approuver » ou « Refuser ».' + m.group(2), t, count=1)
t = ligne_bande(t, 'sont des gestes à deux', '<b>Ajout</b> · « écriture, changement et retrait d’un forfait propre à une société » sont des gestes à deux (administration-de-l-editeur.md l. 30, « Gestes à deux personnes »).')
t = ligne_bande(t, 'porte l’identifiant de cette société', '<b>Ajout</b> · « Forfait propre en attente d’approbation » : le récapitulatif nomme les fonctions qu’il garde, le plafond du devis, la commission et la place comprise ; il porte l’identifiant de cette société et ne se lit que dans son espace et dans la fiche de l’éditeur (administration-de-l-editeur.md l. 32).')
t = change(t, 'Forfait propre écrit par l’éditeur (geste à deux) (administration-de-l-editeur.md l. 32).')
ecrire('N25.21-geste-formule-propre-en-attente', t)

t = avant('N25.21-geste-formule-propre-refus-meme-operateur')
t = titre(t, 'Geste à deux : formule propre, refus pour l’opérateur qui l’a préparé', 'Geste à deux : forfait propre, refus pour l’opérateur qui l’a préparé')
t = geste(t)
t = ligne_bande(t, 'sont des gestes à deux', '<b>Ajout</b> · « écriture, changement et retrait d’un forfait propre à une société » sont des gestes à deux ; le récapitulatif du forfait propre nomme les fonctions qu’il garde, le plafond du devis, la commission et la place comprise (administration-de-l-editeur.md l. 30, « Gestes à deux personnes » ; administration-de-l-editeur.md l. 32).')
t = change(t, 'Fiche et factures d’une société vues par l’éditeur (administration-de-l-editeur.md l. 46).')
ecrire('N25.21-geste-formule-propre-refus-meme-operateur', t)

# ------------------------------------------------------------------------------------------------ C11 fiche société validée
t = avant('N25.4-fiche-societe-validee-abonnement')
t = rep(t, '<div><span>Formule</span><b>Complète · chaque mois</b></div>',
        '<div class="wbh-large"><span>Forfait et fonctions</span><b>Forfait + ' + ', '.join(HUIT) + ' · chaque mois</b></div>'
        '<div><span>Plafond</span><b>Atteint</b></div>')
t = rep(t, '<b>13, dont 3 compris</b>', '<b>13, dont 1 compris</b>')
t = ligne_bande(t, '« Formule Complète', '<b>Changé</b> · « Établissements 5, dont 1 compris Factures par mois 200, dont 20 comprises » ; la fiche ne montre aucun montant ni le nombre de factures d’un mois ; cinq établissements ouverts au 03/12/2027, Saint-Denis · Centre (SDE) compris (QM183) (administration-de-l-editeur.md l. 97 ; QM178, QM183)')
t = style(t, '.p24-kv .wbh-large{grid-column:1/-1}')
t = change(t, 'Fiche d’une société vue par l’éditeur : l’abonnement sans montant (administration-de-l-editeur.md l. 46).')
ecrire('N25.4-fiche-societe-validee-abonnement', t)


# ------------------------------------------------------------------------------------------------ Écrans nouveaux
def lire(nom):
    with open(EC + nom + '.html', encoding='utf-8') as h:
        return h.read()


def hors_bande(t, paires):
    a = t.index('</aside>')
    tete, corps = t[:a], t[a:]
    for x, y in paires:
        assert x in corps, x
        corps = corps.replace(x, y)
    return tete + corps


def en_operateur(t, lettre, role):
    return hors_bande(t, [('Opérateur A', 'Opérateur ' + lettre), ('Administrateur de l’éditeur', role), ('>OA<', '>O' + lettre + '<')])


ONGLETS_C = ('<div class="cx-tabs p21-t" role="tablist"><button aria-selected="false" class="" role="tab" type="button">Factures et avoirs</button>'
             '<button aria-selected="true" class="on" role="tab" type="button">Commissions</button></div>')
MOB_B = '<b>Opérateur B</b> · Opérateur · Session jusqu’à 17:42 · <a href="#">Déconnexion</a>'
CHERCHE = ('<div class="champ wbh-cherche"><label class="champ__libelle" for="societe">Société (SIREN ou dénomination)</label>'
           '<input class="champ__saisie" id="societe" name="societe" type="search" value=""/></div>')
UUID_ME = '3f6abaff-1b2d…'
UUID_MF = '3f6b17cc-1b30…'
AU_JOURNAL = ('Jamais un client, un identifiant de Stripe ni le montant d’un paiement. Chaque lecture s’inscrit au journal de l’éditeur.')
CSS_C = CSS_SL + ('.wbh-cherche{max-width:420px;margin:0 0 12px}@media (min-width:641px){.p24-tab th,.p24-tab td{padding-left:6px;padding-right:6px}'
                  '.p24-tab td>.p24-mono{white-space:nowrap}.p24-tab .wbh-sl .p24-mono{font-size:11px;white-space:nowrap}}' + '@media (max-width:640px){.p24-tab td .bouton{box-sizing:border-box;min-width:0;max-width:100%}}')


def menu_operateur(t):
    """Menu du rôle « Opérateur », comme sur « À traiter » : sans les pages de l'administrateur."""
    a = t.index('<nav')
    b = t.index('</nav>', a)
    nav = t[a:b]
    for nom in ('Opérateurs', 'Journaux du système', 'Statistiques'):
        cibles = [x for x in re.findall(r'<button class="ni[^"]*" data-a="go" type="button">.*?</button>', nav, re.S) if '>' + nom + '<' in x]
        assert len(cibles) == 1, (nom, len(cibles))
        nav = nav.replace(cibles[0], '')
    return t[:a] + nav + t[b:]


def ecran_commissions(nom, titre_page, sous, corps, bande_ecran, ajouts, lettre='B'):
    t = lire('N25.16-vue-du-mois')
    t = titre(t, 'Abonnements et factures', titre_page)
    t = menu_operateur(en_operateur(t, lettre, 'Opérateur'))
    ico = icone(t)
    a = t.index('<div class="acts">') + len('<div class="acts">')
    actions = t[a:t.index('</div></header><div class="fi-stack">', a)]
    t = principal(t, entete(MOB_B, 'Abonnements et factures', sous, actions) + pile(ONGLETS_C + corps(ico)))
    t = nouvelle_bande(t, bande_ecran, ajouts)
    t = style(t, CSS_C)
    ecrire(nom, t)


def totaux(ico):
    voir = bouton('Voir la liste')
    mois = tableau(['Mois', 'Paiements', 'Somme retenue', ''], [['Novembre 2027', '82', '18,04 €', voir]])
    lignes = [[ME + sous_ligne(UUID_ME + ' · SIREN 005 569 900'), '57', '12,54 €', voir],
              [MF + sous_ligne(UUID_MF + ' · SIREN 007 788 995'), '25', '5,50 €', voir]]
    par = CHERCHE + tableau(['Société', 'Paiements', 'Somme retenue', ''], lignes)
    return (carte(ico, 'Totaux de chaque mois', mois, 'Commissions de chaque paiement en ligne, toutes les sociétés additionnées.')
            + carte(ico, 'Novembre 2027, par société', par)
            + '<div class="p24-note"><div>' + AU_JOURNAL + '</div></div>')


ecran_commissions(
    'N25.16-commissions-totaux-du-mois', 'Commissions : totaux de chaque mois', 'Les commissions du paiement en ligne, vues par l’éditeur', totaux,
    'Onglet « Commissions » de « Factures de PILIQI » : les totaux de chaque mois, de toutes les sociétés et par société (commission-paiement-en-ligne.md l. 32 ; administration-de-l-editeur.md l. 46).',
    ['totaux lus dans les totaux du mois : nombre de paiements et somme retenue, jamais le montant d’un paiement (commission-paiement-en-ligne.md l. 29).',
     'recherche d’une société par SIREN ou dénomination ; chaque société par son uuid, sa dénomination et son SIREN (commission-paiement-en-ligne.md l. 32).',
     'état vide d’un mois sans commission : « Aucune commission ce mois-ci. » (commission-paiement-en-ligne.md l. 32).',
     'un compte limité à l’approbation ne lit pas cet onglet (commission-paiement-en-ligne.md l. 32 ; administration-de-l-editeur.md l. 46).'])


def liste(ico):
    facture_me = 'Facturée' + sous_ligne(mono('K7Q2XD9M4PTH8WRC-000013'))
    facture_mf = 'Facturée' + sous_ligne(mono('R2H7KD5W9CL4P8NA-000012'))
    s_me = ME + sous_ligne(UUID_ME + ' · SIREN 005 569 900')
    s_mf = MF + sous_ligne(UUID_MF + ' · SIREN 007 788 995')

    def etab(nom, code):
        return nom + sous_ligne(code)

    donnees = [
        ('30/11/2027', s_me, etab('Paris 11e · Oberkampf', 'PAR'), 'PS-7Q2F-0B19', '20 %', facture_me),
        ('30/11/2027', s_me, etab('Cayenne · Centre', 'CAY'), 'PS-7Q2F-0B18', 'sans TVA', facture_me),
        ('29/11/2027', s_mf, etab('Lyon · Les Halles', 'LYO'), 'PS-5M8C-0C12', '20 %', facture_mf),
        ('29/11/2027', s_me, etab('Saint-Denis · Centre', 'SDE'), 'PS-7Q2F-0B16', '8,5 %', facture_me),
        ('28/11/2027', s_me, etab('Montreuil · Croix-de-Chavaux', 'MTR'), 'PS-7Q2F-0B15', '20 %', facture_me),
        ('28/11/2027', s_me, etab('Vincennes · Château', 'VIN'), 'PS-7Q2F-0B14', '20 %', facture_me),
        ('27/11/2027', s_mf, etab('Lyon · Les Halles', 'LYO'), 'PS-5M8C-0C09', '20 %', facture_mf),
        ('26/11/2027', s_me, etab('Montreuil · Croix-de-Chavaux', 'MTR'), 'PS-7Q2F-0B09', '20 %', facture_me),
    ]
    lignes = [[d, s, e, mono(r), tx_, '0,22 €', f] for d, s, e, r, tx_, f in donnees]
    filtre = ('<div class="p25-filtres"><div class="f"><span class="lib">Sociétés</span><div class="p25-sel"><span class="on">Toutes</span>'
              '<span>Une société</span></div></div></div>')
    corps = filtre + CHERCHE + tableau(['Date', 'Société', 'Établissement', 'Référence PILIQI', 'Taux', 'Somme retenue', 'État et facture'], lignes)
    corps += '<div class="p24-btns" style="margin-left:0">' + bouton('Page suivante') + '</div>'
    return (carte(ico, 'Commissions de novembre 2027', corps, 'Toutes les sociétés, par date, la plus récente en tête.')
            + '<div class="p24-note"><div>' + AU_JOURNAL + '</div></div>')


ecran_commissions(
    'N25.16-commissions-liste-du-mois', 'Commissions : liste d’un mois', 'Les commissions du paiement en ligne, vues par l’éditeur', liste,
    'Onglet « Commissions » : la liste des commissions d’un mois, lue par page (commission-paiement-en-ligne.md l. 32).',
    ['chaque ligne : date, société (uuid, dénomination, SIREN), établissement (nom et code), référence PILIQI du paiement, taux, somme retenue, état et numéro de sa facture ; jamais un client, un identifiant de Stripe ni le montant du paiement (commission-paiement-en-ligne.md l. 32).',
     '« Page suivante » : la lecture se fait après la dernière ligne vue, sans numéro de page (commission-paiement-en-ligne.md l. 32).',
     'état vide d’une recherche sans résultat : « Aucune commission pour cette recherche. » (commission-paiement-en-ligne.md l. 32).',
     'références, dates et numéros d’exemple ; un compte limité à l’approbation ne lit pas cette liste (commission-paiement-en-ligne.md l. 32).'])

# refus
t = lire('N25.16-vue-du-mois')
t = titre(t, 'Abonnements et factures', 'Commissions : page fermée à ce compte')
t = en_operateur(t, 'F', 'Compte limité à l’approbation')
a = t.index('<button class="ni"', t.index('<nav'))
b = t.index('</nav>', a)
menu = re.findall(r'<button class="ni[^"]*" data-a="go" type="button">.*?</button>', t[a:b], re.S)
a_traiter = [x for x in menu if '>À traiter<' in x]
assert len(a_traiter) == 1
t = t[:a] + re.sub(r'<span class="p25-cpt">\d+</span>', '', a_traiter[0]) + t[b:]
t = rep(t, '<span class="badge">1</span>', '')
t = re.sub(r'<button class="srch".*?</button>', '', t, count=1, flags=re.S)
t = principal(t, '<p class="p25-mob"><b>Opérateur F</b> · Compte limité à l’approbation · Session jusqu’à 17:42 · <a href="#">Déconnexion</a></p>'
              + pile('<div class="alerte alerte--danger" role="alert"><div class="alerte__texte"><p>Cette page n’est pas ouverte à votre compte.</p></div></div>'))
t = nouvelle_bande(t, 'L’onglet « Commissions » refusé à un compte limité à l’approbation (commission-paiement-en-ligne.md l. 32).',
                   ['un compte limité à l’approbation ne lit que le geste et ce qu’il touche : ni les commissions ni les factures de PILIQI (administration-de-l-editeur.md l. 34 ; commission-paiement-en-ligne.md l. 32).',
                    'le refus est une alerte claire, sans aucune donnée ni geste de la page (commission-paiement-en-ligne.md l. 32).'])
ecrire('N25.16-commissions-refus-approbation', t)

# À traiter
t = lire('N25.7-a-traiter-gestes-a-approuver')
t = titre(t, 'À traiter : gestes à approuver', 'À traiter : commissions du paiement en ligne')
a = t.index('<div class="p24-tw">', t.index('<main'))
b = t.index('</div></div></div></div></main>', a)
onglets = t[t.index('<div class="cx-tabs p21-t"'):a]
onglets = rep(onglets, '<button aria-selected="true" class="on" role="tab" type="button">Gestes à approuver</button>',
              '<button aria-selected="false" class="" role="tab" type="button">Gestes à approuver</button>')
onglets = rep(onglets, '</div>', '<button aria-selected="true" class="on" role="tab" type="button">Commissions</button></div>')
debut = t.index('<div class="cx-tabs p21-t"')
ico_commission = ('<span class="p24-ico"><svg aria-hidden="true" class="i" fill="none" height="18" stroke="currentColor" stroke-linecap="round" '
                  'stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="18"><path d="M12 8v5M12 16.5h.01"></path>'
                  '<circle cx="12" cy="12" r="9"></circle></svg></span>')
MARQUER = '<div class="p24-btns" style="margin-left:0">' + bouton('Marquer traitée', 'principal') + '</div>'
SOC_ME = ME + ' · SIREN 005 569 900 · ' + mono(UUID_ME)
SOC_MF = MF + ' · SIREN 007 788 995 · ' + mono(UUID_MF)
e1 = carte(ico_commission, 'Remboursement d’une commission fait hors de PILIQI',
           kv([('Société', SOC_ME), ('Référence PILIQI du paiement', mono('PS-7Q2F-0A27')), ('Remboursé le', '02/12/2027'), ('Montant remboursé', '0,22 €')])
           + MARQUER)
e2 = carte(ico_commission, 'Aucun passage',
           kv([('Commission de Stripe', mono('fee_1RvK4xExemple01')), ('Date du paiement', '26/11/2027'), ('Somme retenue', '0,22 €'), ('Société', SOC_MF)])
           + MARQUER)
e3 = carte(ico_commission, 'Paiement illisible, compte déconnecté',
           kv([('Commission de Stripe', mono('fee_1RvK4xExemple02')), ('Date du paiement', '28/11/2027'), ('Somme retenue', '0,22 €'), ('Société', 'compte inconnu')])
           + '<p class="wbh-l">Commissions possibles de ce paiement, déjà nées chez PILIQI :</p><ul class="wbh-ul"><li>' + mono('PS-7Q2F-0B14') + ' · ' + SOC_ME
           + '</li><li>' + mono('PS-7Q2F-0B15') + ' · ' + SOC_ME + '</li></ul><p class="wbh-l">Vérifiez-les à l’onglet « Commissions » avant tout remboursement.</p>'
           + MARQUER)
e4 = carte(ico_commission, 'Paiement illisible, compte déconnecté',
           kv([('Commission de Stripe', mono('fee_1RvK4xExemple03')), ('Date du paiement', '29/11/2027'), ('Somme retenue', '0,22 €'), ('Société', 'compte inconnu')])
           + '<p class="wbh-l">Aucune commission possible de ce paiement chez PILIQI.</p>' + MARQUER)
t = t[:debut] + onglets + e1 + e2 + e3 + e4 + t[b:]
assert len(re.findall(r'>À traiter</[a-z]+><span class="p25-cpt">3</span>', t)) == 1
t = re.sub(r'(>À traiter</[a-z]+><span class="p25-cpt">)3(</span>)', r'\g<1>7\2', t)
t = style(t, '.wbh-l{margin:12px 0 0;font-weight:600}.wbh-ul{margin:6px 0 0;padding-left:20px;overflow-wrap:anywhere}.p24-kv b{overflow-wrap:anywhere}')
t = nouvelle_bande(t, '« À traiter » : les entrées de la commission du paiement en ligne et « Marquer traitée » (commission-paiement-en-ligne.md l. 30 ; administration-de-l-editeur.md l. 91).', [
    'remboursement fait hors de PILIQI : la société, la référence PILIQI du paiement, la date et le montant du remboursement, jamais l’identifiant du remboursement chez Stripe (administration-de-l-editeur.md l. 91).',
    'commission sans passage et paiement illisible : la commission de Stripe (« fee_ »), la date du paiement, la somme retenue et la société, ou « compte inconnu » (administration-de-l-editeur.md l. 91).',
    'paiement illisible : les commissions possibles, ou leur absence, dites mot pour mot (administration-de-l-editeur.md l. 91).',
    '« Marquer traitée » ferme l’entrée par un seul opérateur ; il ne fait ni n’empêche l’avoir d’un remboursement (administration-de-l-editeur.md l. 31 ; commission-paiement-en-ligne.md l. 30).',
    'état vide : « À traiter » sans entrée de la commission, sans paiement illisible ni commission possible (administration-de-l-editeur.md l. 91).',
    'onglet « Commissions » ajouté à la file, identifiants « fee_ » et référence d’exemple (commission-paiement-en-ligne.md l. 38).'])
ecrire('N25.7-a-traiter-commissions', t)

# Avoir d'une commission remboursée
t = lire('N25.16-avoir-de-piliqi')
t = titre(t, 'Émettre un avoir de PILIQI', 'Avoir d’une commission remboursée')
ico = icone(t)
MOB_A = '<b>Opérateur A</b> · Administrateur de l’éditeur · Session jusqu’à 17:42 · <a href="#">Déconnexion</a>'
alerte = ('<div class="alerte alerte--info" role="alert"><div class="alerte__texte"><p><b>En attente du second opérateur.</b> Préparé par '
          'Opérateur A le 03/12/2027 à 10:05 · expire le 04/12/2027 à 10:05.</p></div></div>')
s1 = carte(ico, 'La société', kv([('Société', ME), ('SIREN', '005 569 900'), ('Identifiant', mono('3f6abaff-1b2d-43d6-a9e2-5c0a1d7fd459'))]))
choix = tableau(['Choisi', 'Paiement', 'Facture de la commission', 'Remboursé le', 'Montant'],
                [['<input aria-label="Remboursement choisi" checked="" disabled="" type="checkbox"/>', mono('PS-7Q2F-0A27'),
                  'Commissions de novembre 2027' + sous_ligne(mono('K7Q2XD9M4PTH8WRC-000013')), '02/12/2027', '0,22 €']])
s2 = carte(ico, 'Remboursements de commissions sans avoir', choix)
s3 = carte(ico, 'Récapitulatif de l’avoir',
           kv([('Total HT', '−0,18 €'), ('TVA à 20 %', '−0,04 €'), ('Total TTC', '−0,22 €'), ('Règlement', 'Déjà remboursé par Stripe, sans rien à payer ni crédit laissé')]))
s4 = ('<div class="p25-societe"><h4>Ce que verra la société</h4><div class="item"><span>E-mail</span>Avoir de PILIQI avec sa facture et son PDF</div></div>'
      '<div class="p24-note"><div>Un autre opérateur l’approuve depuis sa propre session, dans les 24 heures, sinon il échoit.</div></div>'
      '<div class="p24-btns" style="margin-left:0">' + bouton('Retirer ma préparation') + '</div>')
t = principal(t, entete(MOB_A, 'Avoir d’une commission remboursée', 'Geste à deux · préparé par vous') + pile(alerte + s1 + s2 + s3 + s4))
t = nouvelle_bande(t, 'L’avoir d’une commission remboursée, préparé et en attente du second opérateur (commission-paiement-en-ligne.md l. 30 ; administration-de-l-editeur.md l. 30).', [
    'dans le contexte de la seule société visée, les remboursements de commissions sans avoir : référence PILIQI du paiement, facture de la commission, date et montant, jamais l’identifiant du remboursement chez Stripe ni les entrées de « À traiter » (commission-paiement-en-ligne.md l. 30).',
    'une ligne au taux de sa facture : HT, TVA et TTC en négatif, déjà remboursé par Stripe, sans rien à payer ni crédit laissé (commission-paiement-en-ligne.md l. 30).',
    'geste à deux opérateurs ; le même opérateur ne peut pas approuver le sien : « Un autre opérateur doit approuver ce geste. » (administration-de-l-editeur.md l. 30 ; administration-de-l-editeur.md l. 34).',
    'état vide : « Aucun remboursement de commission sans avoir. » (commission-paiement-en-ligne.md l. 30).',
    'textes, instants et numéros d’exemple (commission-paiement-en-ligne.md l. 38).'])
t = style(t, CSS_SL)
ecrire('N25.16-avoir-d-une-commission-remboursee', t)

# ------------------------------------------------------------------------------------------------ C12 index
t = avant('index')
for a_, b_ in [
        ('N25.21 · Formule propre à une société', 'N25.21 · Forfait propre à une société'),
        ('sans formule propre</h3>', 'sans forfait propre</h3>'),
        ('Fiche de l’éditeur, onglet « Abonnement » : « Formule propre » à l’état « Aucune » et le bouton « Écrire une formule propre ». ',
         'Fiche de l’éditeur, onglet « Abonnement » : « Forfait propre : aucun » et le bouton « Écrire un forfait propre ». '),
        ('Abonnement, sans formule propre,', 'Abonnement, sans forfait propre,'),
        ('Écrire une formule propre à une société', 'Écrire un forfait propre à une société'),
        ('Formulaire du geste à deux : formule de base, factures par mois du devis, prix, date d’effet, justification, pièce, aperçu, « Préparer ». ',
         'Formulaire du geste à deux : fonctions gardées, factures par mois du devis, prix, plafond, place comprise, commission, date d’effet, justification, pièce, aperçu, « Préparer ». '),
        ('Geste à deux : formule propre,', 'Geste à deux : forfait propre,'),
        ('Abonnement, formule propre en vigueur', 'Abonnement, forfait propre en vigueur'),
        ('La formule propre en vigueur, datée, et les gestes', 'Le forfait propre en vigueur, daté, et les gestes')]:
    assert a_ in t, a_
    t = t.replace(a_, b_)


def vignette(nom, titre_, desc):
    def fig(mode, l):
        m = 'Clair' if mode == 'clair' else 'Sombre'
        return ('      <figure><div class="cadre"><img src="%s-%s-%d.webp" alt="%s, %s, %d px"></div><figcaption>%s · %d px</figcaption></figure>\n'
                % (nom, mode, l, titre_, mode, l, m, l))
    return ('<section class="ecran" id="%s">\n    <div class="ecran__tete"><h3>%s</h3><span class="etiquette">Nouvel écran</span><span class="fichier">%s</span></div>\n'
            '    <p>%s <a href="%s.html">Ouvrir la page</a></p>\n    <div class="grille">\n' % (nom, titre_, nom, desc, nom)
            + fig('clair', 1280) + fig('sombre', 1280) + '    </div>\n    <div class="grille grille--telephone">\n'
            + fig('clair', 390) + fig('sombre', 390) + '    </div>\n  </section>\n  ')


def apres(t, ident, blocs):
    a = t.index('<section class="ecran" id="%s">' % ident)
    b = t.index('</section>', a) + len('</section>')
    return t[:b] + '\n  ' + blocs.rstrip() + t[b:]


t = apres(t, 'N25.7-a-traiter-gestes-a-approuver', vignette('N25.7-a-traiter-commissions', '« À traiter » : commissions du paiement en ligne',
                                                        'Les entrées de la commission et « Marquer traitée ».'))
t = apres(t, 'N25.16-avoir-de-piliqi', vignette('N25.16-avoir-d-une-commission-remboursee', 'Avoir d’une commission remboursée',
                                               'Préparé par un opérateur, en attente du second.'))
t = apres(t, 'N25.16-vue-du-mois',
          vignette('N25.16-commissions-totaux-du-mois', 'Commissions : totaux de chaque mois', 'L’onglet « Commissions » : les totaux de chaque mois.')
          + vignette('N25.16-commissions-liste-du-mois', 'Commissions : liste d’un mois', 'La liste des commissions d’un mois, par page.')
          + vignette('N25.16-commissions-refus-approbation', 'Commissions : page fermée à ce compte', 'Le refus pour un compte limité à l’approbation.'))
t = rep(t, '213 pages', '218 pages')
t = rep(t, '852 images', '872 images')
t = rep(t, '193 écrans nouveaux', '198 écrans nouveaux')
ecrire('index', t)
print('ok')

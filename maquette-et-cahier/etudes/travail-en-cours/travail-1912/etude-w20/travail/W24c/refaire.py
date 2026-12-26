import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24c')
from donnees import *

LIGNE_PRINC = '<li><b>Corrigé le 21/12/2026</b> · même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (charges-et-tva.md l. 12).</li>'
LIGNE_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R14.2-charges-collaboratrice ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (charges-et-tva.md l. 12).</li>'

def nb(s):
    return re.sub(r'(?<=\d) (?=\d{3}\b)', TH, s)

def bande(s, premiere, remplacements=()):
    m = ASIDE.search(s); a = m.group(0)
    marque = '<ul class="annotation__liste">'
    assert a.count(marque) == 1
    a2 = a.replace(marque, marque + premiere, 1)
    for old, new in remplacements:
        a2 = sub(a2, old, new)
    return s[:m.start()] + a2 + s[m.end():]

def piece_de(r):
    if 'Plateforme agréée' in r['smalls']: return r['num'] + '.xml'
    return re.sub(r'[^a-z0-9]+', '-', r['num'].lower()).strip('-') + '.pdf'

def charge_rows(old, ids, specials=None):
    rows = lignes(old)
    assert len(rows) == len(ids), (len(rows), len(ids))
    for r, i in zip(rows, ids):
        r['id'] = i; r['piece'] = piece_de(r)
    return rows

def refaire(dossier, nom, fabrique, premiere, remplacements=()):
    old = rd(T + 'avant/%s/%s.html' % (dossier, nom))
    j = fin_roles(old); k = fin_contenu(old)
    c = fabrique(old)
    new = old[:j] + c + old[k:]
    new = bande(new, premiere, remplacements)
    wr(EC + '%s/%s.html' % (dossier, nom), new)
    return new

TVA_MENS_ESTIM = '9 396,00 €'

def tva_mensuel(d, sub2='achats et charges validées'):
    t = [('14 312,00 €', 'ventes nettes des avoirs'), ('9 025,00 €', sub2),
         ('5 287,00 €', 'avec les seules charges validées, avant le report du crédit'), ('4 916,00 €', 'avec les 2 charges à valider')]
    tab = dict(caption='TVA du mois après le report du crédit : Novembre 2027', colmois='TVA du mois',
               reelle=['14 312,00 €', '9 025,00 €', '5 287,00 €', '0,00 €', '5 287,00 €', '0,00 €'],
               estimee=['14 312,00 €', TVA_MENS_ESTIM, '4 916,00 €', '0,00 €', '4 916,00 €', '0,00 €'])
    return tva(d, t, tab, 'TVA du mois 5\u202f287,00 € − crédit reporté 0,00 € = 5\u202f287,00 € à payer.')

# ---------------------------------------------------------------- page 1 : assistante, Atelier Morel (0427)
def p1(old):
    d = parse(old); tl = d['tuiles']
    rows = charge_rows(old, ['e601', 'e602', 'pc31', 'pc32'])
    t4 = [(eur(tl[0][1]), 'Hors taxes · 84 charges validées'), (eur(tl[1][1]), 'Sur les charges validées'), ('2', 'Déposées, à valider par le cabinet'), ('1', 'En attente d’une correction')]
    et = [('', 'Toute la société et tous les établissements', True), ('_soc', 'Toute la société seulement', False), ('ATM', 'Atelier Morel · Grands Champs', False)]
    role = dict(valide=False, renvoie=False, corrige=False, saisit=True)
    tot_ = tot(old)
    return contenu('0427', t4, et, False, d['grille'], rows, role, tot_, tva_mensuel('0427'))

R_A = ('<li><b>Changé</b> · le bandeau « Écran proposé par le cabinet » n’est plus montré (F14.1) ; l’écran passe au style de l’espace du cabinet : tuiles en rang, filtres en pastilles, tableau type par mois en cases colorées, liste du mois en fiches au téléphone.</li>')
def r_a(types, col=''):
    return (R_A, '<li><b>Changé</b> · le bandeau « Écran proposé par le cabinet » n’est plus montré (F14.1) ; sous les onglets, la page est l’écran de la maquette unique : tuiles, filtres « Période », « Vue » et « Établissement », « Télécharger », « Ajouter une charge »%s, « Ce qui est déjà saisi », « Charges de novembre 2027 »%s et « La TVA du mois ».</li>' % (types, col))
R_B = '<li><b>Retiré</b> · « Types de charge », « Ajouter un type » et « Supprimer un type » : règle charges-et-tva.md, ligne 31, ces réglages sont ceux de la société, le comptable ne les touche pas (F14.9).</li>'
R_C = '<li><b>Changé</b> · « La TVA du mois, telle que votre tableau de bord la compte » devient « La TVA du mois, telle que la société la compte » : ce n’est pas le tableau de bord du cabinet (F14.10).</li>'
R_C2 = (R_C, '<li><b>Changé</b> · « La TVA du mois » reprend l’écran d’origine : son texte, ses quatre tuiles et le tableau « Réelle / Estimation » à la place de la phrase « TVA du mois après le report du crédit » (charges-et-tva.md l. 124).</li>')

REM1 = [r_a(''),
        (R_B, '<li><b>Retiré</b> · « Types de charge » et « Ajouter un type » : seul le comptable qui valide les charges règle les types de la société ; l’assistante, qui ne valide pas, ne les a pas (charges-et-tva.md l. 31, changée le 21/12/2026).</li>'),
        R_C2,
        ('<li><b>Ajout</b> · les boutons « Valider » et « Renvoyer » sont remplacés par une ligne grisée qui dit « Validation : pas pour votre rôle » ; « Ajouter une charge » reste (charges-et-tva.md : l’assistant saisit sans valider).</li>',
         '<li><b>Ajout</b> · pas de « Valider », de « Renvoyer » ni de « Corriger » pour l’assistante, qui saisit sans valider ; « Ajouter une charge », « Modifier » et « Supprimer » restent, et l’icône de la pièce se lit encore (charges-et-tva.md l. 20 ; equipe-du-cabinet.md l. 39).</li>')]

# ---------------------------------------------------------------- page 2 : sans report du crédit, Mobile Express (0641)
def p2(old):
    d = parse(old); tl = d['tuiles']
    rows = charge_rows(old, ['e611', 'e612', 'pc33'])
    for r, e in zip(rows, ['Paris 11e · Oberkampf', 'Montreuil · Croix-de-Chavaux', 'Paris 11e · Oberkampf']): r['etab'] = e
    t4 = [(eur(tl[0][1]), 'Hors taxes · 151 charges validées'), (eur(tl[1][1]), 'Sur les charges validées'), ('1', 'Déposées, à vous de valider'), ('0', 'Aucune')]
    et = [('', 'Paris 11e · Oberkampf et Montreuil · Croix-de-Chavaux', True), ('PAR', 'Paris 11e · Oberkampf', False), ('MTR', 'Montreuil · Croix-de-Chavaux', False)]
    role = dict(valide=True, renvoie=True, corrige=True, saisit=True)
    t = [('14 312,00 €', 'ventes nettes des avoirs'), ('9 025,00 €', 'achats et charges validées'),
         ('5 287,00 €', 'avec les seules charges validées, avant le report du crédit'), ('4 916,00 €', 'avec les 2 charges à valider')]
    tv = tva('0641', t, None, 'Sans le report du crédit de TVA : votre lien n’ouvre que 2 des 3 établissements, le crédit de la société n’est pas compté ici.', note=False)
    return contenu('0641', t4, et, True, d['grille'], rows, role, tot(old), tv, etab_col=True, suppr=True)

REM2 = [r_a(', « Types de charge », « Ajouter un type », « Supprimer un type »', ' (avec la colonne « Établissement », le lien en ouvrant plusieurs)'),
        (R_B, '<li><b>Changé</b> · « Types de charge », « Ajouter un type » et « Supprimer un type » sont présents, comme sur l’écran d’origine : le comptable qui valide les charges règle les types de la société (charges-et-tva.md l. 31, changée le 21/12/2026 ; F14.9 ne vaut plus).</li>'),
        R_C2[:1] + ('<li><b>Changé</b> · « La TVA du mois » reprend l’écran d’origine : son texte et ses quatre tuiles (charges-et-tva.md l. 124).</li>',),
        ('<li><b>Changé</b> · « TVA du mois après le report du crédit » devient « Sans le report du crédit de TVA » quand le lien n’ouvre pas tous les établissements (charges-et-tva.md, ligne 95) ; le filtre d’établissement ne propose que les deux établissements ouverts, sans compter le troisième ni le nommer.</li>',
         '<li><b>Changé</b> · le tableau « TVA du mois après le report du crédit » n’est pas montré : la phrase « Sans le report du crédit de TVA » le remplace quand le lien n’ouvre pas tous les établissements (charges-et-tva.md, ligne 95 ; charges-et-tva.md l. 100) ; le filtre d’établissement ne propose que les deux établissements ouverts, sans compter le troisième ni le nommer.</li>')]

# ---------------------------------------------------------------- page 3 : sans signataire, Maison Ferrand (0702)
def p3(old):
    d = parse(old); tl = d['tuiles']
    rows = charge_rows(old, ['e621', 'pc34', 'pc35'])
    for r, e in zip(rows, ['Lyon · Les Halles', 'Lyon · Les Halles', 'Fort-de-France · Martinique']): r['etab'] = e
    t4 = [(eur(tl[0][1]), 'Hors taxes · 116 charges validées'), (eur(tl[1][1]), 'Sur les charges validées'), ('5', 'Déposées, à valider par le cabinet'), ('0', 'Aucune')]
    et = [('', 'Lyon · Les Halles et Fort-de-France · Martinique', True), ('LYO', 'Lyon · Les Halles', False), ('FDF', 'Fort-de-France · Martinique', False)]
    role = dict(valide=False, renvoie=False, corrige=False, saisit=True)
    return contenu('0702', t4, et, False, d['grille'], rows, role, tot(old), tva_mensuel('0702'), etab_col=True, bandeau=d['bandeau'])

REM3 = [r_a('', ' (avec la colonne « Établissement », le lien en ouvrant plusieurs)'),
        (R_B, '<li><b>Retiré</b> · « Types de charge » et « Ajouter un type » : seul le comptable qui valide les charges règle les types de la société ; sans signataire valable, aucune validation n’est possible et ils ne sont pas montrés (charges-et-tva.md l. 31, changée le 21/12/2026).</li>'),
        R_C2,
        ('« Valider », « Renvoyer » et « Corriger » sont grisés, la saisie et la collecte restent permises (charges-et-tva.md, ligne 20).</li>',
         '« Valider », « Renvoyer » et « Corriger » ne sont pas montrés, « Modifier » et « Supprimer » restent : la saisie et la collecte restent permises (charges-et-tva.md l. 20 ; equipe-du-cabinet.md l. 37).</li>')]

# ---------------------------------------------------------------- pages 4 à 8 : Lebrun Mobile (0633), Inès B.
IDS_L = ['e286', 'e290', 'e295', 'e288', 'e294', 'pc21', 'e287', 'pc22']
def lebrun(old):
    d = parse(old); tl = d['tuiles']
    rows = charge_rows(old, IDS_L)
    for r in rows:
        if r['id'] == 'pc21': r['piece'] = 'FE-27-4410.xml'
        if r['id'] == 'pc22':
            r['piece'] = 'marketplace-commissions-novembre-2027.pdf'
            r['smalls'] = ['Saisie du client · N. Lebrun']
    t4 = [(eur(tl[0][1]), 'Hors taxes · 116 charges validées'), (eur(tl[1][1]), 'Sur les charges validées'), ('2', 'Déposées, à vous de valider'), ('0', 'Aucune')]
    et = [('', 'Toute la société et tous les établissements', True), ('_soc', 'Toute la société seulement', False), ('LYN', 'Lyon 3e · Guillotière', False)]
    role = dict(valide=True, renvoie=True, corrige=True, saisit=True)
    t = [('14 312,00 €', 'ventes nettes des avoirs'), ('9 025,00 €', 'achats 8 318,20 € + charges validées 706,80 €'.replace('8 318', '8\u202f318')),
         ('5 287,00 €', 'avec les seules charges validées, avant le report du crédit'), ('4 916,00 €', 'avec les 2 charges à valider')]
    tab = dict(caption='TVA du trimestre après le report du crédit : 4e trimestre 2027', colmois='TVA du trimestre',
               reelle=['27 792,00 €', '17 785,00 €', '10 007,00 €', '0,00 €', '10 007,00 €', '0,00 €'],
               estimee=['27 792,00 €', '18 156,00 €', '9 636,00 €', '0,00 €', '9 636,00 €', '0,00 €'])
    tv = tva('0633', t, tab, 'TVA du trimestre 10\u202f007,00 € − crédit reporté 0,00 € (non déclaré).')
    return contenu('0633', t4, et, True, d['grille'], rows, role, tot(old), tv)

if __name__ == '__main__':
    refaire('images-module-14', 'R14.2-charges-assistante', p1, LIGNE_PRINC, REM1)
    refaire('images-module-14', 'R14.2-charges-sans-report-du-credit', p2, LIGNE_PRINC, REM2)
    refaire('images-module-14', 'R14.2-charges-sans-signataire', p3, LIGNE_PRINC, REM3)
    refaire('images-module-17', 'N17.12-modification-charge-formulaire-edition-apres', lebrun, LIGNE_PRINC)
    refaire('images-module-14', 'R14.2-renvoyer-une-charge', lebrun, LIGNE_FOND)
    refaire('images-module-17', 'N17.12-modification-charge-formulaire-edition', lebrun, LIGNE_FOND)
    refaire('images-module-17', 'F17.12-R14.2-charges-collaboratrice', lebrun, LIGNE_PRINC)
    refaire('images-module-17', 'F17.12-R14.2-renvoyer-une-charge', lebrun, LIGNE_FOND)
    print('ok')

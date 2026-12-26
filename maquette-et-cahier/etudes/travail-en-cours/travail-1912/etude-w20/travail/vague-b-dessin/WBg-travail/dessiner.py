import json, os, re, shutil

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
lot = json.load(open(W + '/lots/WBg.json', encoding='utf-8'))

BULLE = 'Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.'
CASE = ('J’accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, 0,22 € TTC, '
        'en plus de ses propres frais.')
MOTIF_COM = 'Motif : Commission de PILIQI, facture attendue'


def un(s, avant, apres, nb=1):
    k = s.count(avant)
    assert k == nb, ('%d au lieu de %d' % (k, nb), avant[:90])
    return s.replace(avant, apres)


def couper(s):
    m = re.search(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', s, re.S)
    return s[:m.start()], m.group(0), s[m.end():]


def sans_marques(h):
    """Ôte les marques de travail (classes ajout, ajout-ligne ; data-etiquette), garde l'élément et les modificateurs sans place."""
    def balise(m):
        b = m.group(0)
        def classes(c):
            reste = [x for x in c.group(1).split() if x not in ('ajout', 'ajout-col', 'ajout-ligne', 'ajout--menu')]
            return (' class="%s"' % ' '.join(reste)) if reste else ''
        b = re.sub(r'\s+class="([^"]*)"', classes, b)
        return re.sub(r'\s+data-etiquette="Ajout"', '', b)
    return re.sub(r'<(?:div|tr|th|td|p|li|section)\b[^<>]*(?:class="(?:[^"]* )?ajout[^"]*"|data-etiquette=)[^<>]*>', balise, h)


def cellule(libelle, valeur):
    return '<td class="num" data-l="%s">%s</td>' % (libelle, valeur)


def tableau_versements(h, lignes, sous_lignes=0):
    i = h.index('<h2 class="carte__titre">Versements de Stripe à affecter</h2>')
    j = h.index('</table>', i)
    t = h[i:j]
    t = un(t, '<th class="num">Frais</th>', '<th class="num">Frais de Stripe</th><th class="num">Commission de PILIQI</th>')
    for ancien, frais, commission in lignes:
        t = un(t, cellule('Frais', ancien), cellule('Frais de Stripe', frais) + cellule('Commission de PILIQI', commission))
    if sous_lignes:
        t = un(t, '<td colspan="4"></td>', '<td colspan="5"></td>', sous_lignes)
    assert 'data-l="Frais"' not in t
    return h[:i] + t + h[j:]


STYLE_1280 = ('<style>@media (min-width:641px){'
              'table.wbg-vers th,table.wbg-vers td,table.wbg-remb th,table.wbg-remb td{padding-left:7px;padding-right:7px}'
              'table.wbg-vers th,table.wbg-remb th{white-space:normal;vertical-align:bottom}'
              '.apercu.apercu--defile .apercu__table.wbg-remb th,.apercu.apercu--defile .apercu__table.wbg-remb td'
              '{padding-left:7px;padding-right:7px;white-space:normal;min-width:0}'
              '.apercu--rembs .apercu__table.wbg-remb{min-width:0}'
              '.apercu.apercu--defile .apercu__table.wbg-remb td[data-l="Date"]{white-space:nowrap}'
              'table.wbg-vers td:first-child{min-width:168px}'
              'table.wbg-vers .p23-mono{white-space:nowrap}'
              '}</style>')


def tableaux_1280(h, ident):
    """Les tableaux des versements et des remboursements tiennent à 1 280 px (alerte « élément hors de l’écran »)."""
    titres = [('Remboursements à rapprocher', 'wbg-remb')]
    if ident != 'WBg-C16':
        titres.append(('Versements de Stripe à affecter', 'wbg-vers'))
    for titre, classe in titres:
        k = h.index(titre + '</h2>')
        m = h.index('<table class="apercu__table', k)
        assert m - k < 3000, (ident, titre, m - k)
        h = h[:m] + h[m:].replace('<table class="apercu__table', '<table class="apercu__table ' + classe, 1)
    return un(h, '</head>', STYLE_1280 + '</head>')


def champ(v, classe=''):
    return '<td%s><input autocomplete="off" class="champ__saisie champ__saisie--petit" value="%s"/></td>' % (classe, v)


PART_COM = '<tr>' + champ('En attente (4711)') + champ(MOTIF_COM) + champ('− 1,32', ' class="num"') + '</tr>'
L1202 = ('28,60 €', '27,28 €', '1,32 €')
L1130 = ('15,40 €', '14,96 €', '0,44 €')
L1206 = ('23,53 €', '22,87 €', '0,66 €')

CASES_PAGE = {'WBg-C%d' % i for i in list(range(8, 15)) + list(range(17, 25))}


def corps(ident, h):
    if ident in ('WBg-C1', 'WBg-C2', 'WBg-C15'):
        fin = 'puis chaque établissement qui a le sien.</p>'
        h = un(h, fin, fin + '<p class="p23-carte__sous">' + BULLE + '</p>')
    if ident in CASES_PAGE:
        h = un(h, 'PILIQI ne le touche jamais et ne prend rien dessus.',
               'PILIQI ne le touche jamais ; sur chaque paiement réussi, Stripe retient la commission de PILIQI.')
    if ident == 'WBg-C22':
        h = un(h, '</p></div><div class="fenetre__pied">',
               '</p><div class="choix-motif"><label class="choix-motif__option" for="commission-acceptee">'
               '<input type="checkbox" name="commission-acceptee" id="commission-acceptee" value="1"><span>' + CASE +
               '</span></label></div></div><div class="fenetre__pied">')
        h = un(h, '<a class="bouton bouton--principal" href="#">Continuer vers Stripe</a>',
               '<button class="bouton bouton--principal" type="button" disabled>Continuer vers Stripe</button>')
    if ident == 'WBg-C3':
        h = un(h, 'Versement choisi : VERS-7Q2F-1202. La société n’a pas encore saisi la charge de Stripe : les frais se mettent en attente.',
               'Versement choisi : VERS-7Q2F-1202, 6 paiements pour 1 420,06 €. La société n’a pas encore saisi la charge de Stripe : '
               'les frais de Stripe, 27,28 €, se mettent en attente. La commission de PILIQI retenue, 1,32 €, se met aussi en attente, '
               'motif « Commission de PILIQI, facture attendue », jusqu’à sa facture du mois.')
        ligne = champ('− 28,60', ' class="num"') + '</tr>'
        h = un(h, ligne, champ('− 27,28', ' class="num"') + '</tr>' + PART_COM)
    if ident == 'WBg-C4':
        h = un(h, 'Les parts sont remplies, chacune reste modifiable.',
               'Les parts sont remplies, chacune reste modifiable : les frais de Stripe, 27,28 €, vont à leur charge ; la commission '
               'de PILIQI, 1,32 €, reste en attente, motif « Commission de PILIQI, facture attendue », jusqu’à sa facture du mois.')
        ligne = champ('− 28,60', ' class="num"') + '</tr>'
        h = un(h, ligne, champ('− 27,28', ' class="num"') + '</tr>' + PART_COM)
    if ident == 'WBg-C5':
        h = un(h, 'net 1 391,46 € (paiements 1 420,06 €, frais 28,60 €)',
               'net 1 391,46 € · Paiements 1 420,06 € · Frais de Stripe 27,28 € · Commission de PILIQI 1,32 €')
    if ident == 'WBg-C6':
        h = tableau_versements(h, [L1202, L1130])
    if ident == 'WBg-C7':
        h = tableau_versements(h, [L1206, L1202, L1130], sous_lignes=2)
    if ident == 'WBg-C16':
        h = un(h, '€ de paiements en ligne soldés (5118) et 28,60 € de frais de Stripe mis en attente (4711), motif « Frais de Stripe, facture attendue ».',
               '€ de paiements en ligne soldés (5118), 27,28 € de frais de Stripe mis en attente (4711), motif « Frais de Stripe, facture attendue », '
               'et 1,32 € de commission de PILIQI mis en attente (4711), motif « Commission de PILIQI, facture attendue », jusqu’à sa facture du mois.')
    if ident in ('WBg-C3', 'WBg-C4', 'WBg-C6', 'WBg-C7'):
        assert '<tr class="p23-aj">' in h
        h = h.replace('<tr class="p23-aj">', '<tr>')
    if ident in ('WBg-C6', 'WBg-C7', 'WBg-C16'):
        h = tableaux_1280(h, ident)
    return sans_marques(h)


def bande(ident, b, e):
    if ident in ('WBg-C1', 'WBg-C2', 'WBg-C15'):
        b = un(b, 'api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')
    for ancien, neuf in (('comptabilite.md l. 92', 'comptabilite-cloture-banque-et-tresorerie.md l. 37'),
                         ('comptabilite.md l. 91', 'comptabilite-cloture-banque-et-tresorerie.md l. 35')):
        if any(x['texte'] == ancien for x in e['bande_doit_disparaitre']):
            assert ancien in b
            b = b.replace(ancien, neuf)
    if ident in ('WBg-C17', 'WBg-C18'):
        lis = [x for x in re.findall(r'<li>(?:(?!</li>).)*</li>', b, re.S) if 'ne prend rien dessus' in x]
        assert len(lis) == 1
        b = un(b, lis[0],
               '<li><b>Changé</b> · le texte d’en-tête de la page : les clients paient sur le compte Stripe de SAS Mobile Express, par carte '
               'bancaire, Apple Pay et Google Pay compris, ni depuis leur banque ni par PayPal ; PILIQI ne touche jamais l’argent ; Stripe retient sur chaque paiement réussi la '
               'commission de PILIQI '
               '(integrations-et-paiement-en-ligne.md l. 16 ; integrations-et-paiement-en-ligne.md l. 19, l. 20, l. 21 et l. 22 (QP1) ; donnees-fixes-des-images.md l. 170 (QM99)).</li>')
    ajout = ''.join('<li><b>Changé</b> · %s</li>' % x.split('· ', 1)[1] for x in e['ligne_changee_proposee'])
    return un(b, '</ul>', ajout + '</ul>')


ecrites = 0
for e in lot['pages_a_corriger']:
    c, ident = e['chemin'], e['id']
    page = EC + '/' + c
    copie = W + '/' + lot['copies_avant'] + c.replace('/', '__')
    os.makedirs(os.path.dirname(copie), exist_ok=True)
    if not os.path.exists(copie):
        shutil.copy2(page, copie)
    s = open(copie, encoding='utf-8', newline='').read()
    av, b, ap = couper(s)
    neuf = corps(ident, av + '\x00' + ap).split('\x00')
    assert len(neuf) == 2
    t = neuf[0] + bande(ident, b, e) + neuf[1]
    if t != open(page, encoding='utf-8', newline='').read():
        open(page, 'w', encoding='utf-8', newline='').write(t)
        ecrites += 1
print('pages écrites', ecrites)

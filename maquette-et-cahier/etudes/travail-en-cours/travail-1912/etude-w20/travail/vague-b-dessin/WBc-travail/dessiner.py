#!/usr/bin/env python3
# Dessin du lot WBc : relit les copies « avant » et récrit les pages ; relançable.
import json, os, re

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV = W + 'travail/vague-b-dessin/avant/WBc/'
LOT = json.load(open(W + 'lots/WBc.json', encoding='utf-8'))
E = {e['id']: e for e in LOT['pages_a_corriger']}


def lire_avant(ident):
    return open(AV + E[ident]['chemin'].replace('/', '__'), encoding='utf-8').read()


def couper(s):
    i = s.find('<aside')
    j = s.find('</aside>') + len('</aside>')
    assert 0 < i < j
    return [s[:i], s[i:j], s[j:]]


def rep(t, old, new, n=None):
    c = t.count(old)
    assert c >= 1 and (n is None or c == n), (old[:120], c, n)
    return t.replace(old, new)


def demarquer(t):
    def cls(m):
        jetons = [j for j in m.group(1).split()
                  if j not in ('ajout', 'ajout-col', 'ajout-ligne', 'p24-ligne-aj') and not j.startswith('ajout--')]
        return ' class="%s"' % ' '.join(jetons) if jetons else ''
    t = re.sub(r' class="([^"]*)"', cls, t)
    return re.sub(r' data-etiquette="[^"]*"', '', t)


def changer(bande, ident):
    lignes = ''.join('<li><b>Changé</b> · %s</li>' % x[len('Changé · '):] for x in E[ident]['ligne_changee_proposee'])
    return rep(bande, '</ul></aside>', lignes + '</ul></aside>', 1)


def ecrire(chemin, s):
    if os.path.exists(EC + chemin) and open(EC + chemin, encoding='utf-8').read() == s:
        return
    open(EC + chemin, 'w', encoding='utf-8').write(s)


def page(ident, corps, bande=None, tete=None, marques=False):
    s = lire_avant(ident)
    h, a, b = couper(s)
    if marques:
        b = demarquer(b)
    b = corps(b)
    if bande:
        a = bande(a)
    a = changer(a, ident)
    if tete:
        h = tete(h)
    ecrire(E[ident]['chemin'], h + a + b)


def montants(t, paires):
    for old, new in paires:
        t = rep(t, old, new)
    return t


# ------------------------------------------------------------------ C1 à C7, C20 : montants seuls
def c1_bande(a):
    a = rep(a, 'caisse-et-clotures.md l. 147', 'conservation-et-effacements.md l. 52', 1)
    a = rep(a, 'caisse-et-clotures.md l. 143', 'conservation-et-effacements.md l. 48', 1)
    return rep(a, '« 50,40 € TTC restent dus » ; facture T5N9XW2K7QDV4M8R-000011 : la Complète et 1 compte en plus, du 01 au '
                  '15/11/2027, 42,00 € HT (abonnements-formules.md l. 49, l. 53)',
               '« 56,40 € TTC restent dus » ; facture T5N9XW2K7QDV4M8R-000011 : les huit fonctions, au plafond, et 3 comptes en '
               'plus, du 01 au 15/11/2027 : 47,00 € HT (abonnements-formules.md l. 54, l. 37)', 1)


page('WBc-C1', lambda b: rep(b, '50,40 €', '56,40 €'), c1_bande, marques=True)

for i in ('WBc-C2', 'WBc-C3', 'WBc-C4'):
    page(i, lambda b: rep(b, '270,00 €', '282,00 €'),
         lambda a: rep(a, '270,00 € dus depuis le 15/11/2027', '282,00 € dus depuis le 15/11/2027', 1), marques=True)

for i in ('WBc-C5', 'WBc-C6'):
    page(i, lambda b: rep(b, '308,12 €', '320,12 €'), marques=True)

for i in ('WBc-C7', 'WBc-C20'):
    page(i, lambda b: rep(b, '270,00 €', '282,00 €'))


# ------------------------------------------------------------------ liste « Factures de PILIQI » de Mobile Express
def liste_me(b):
    return montants(b, [('270,00 €', '282,00 €'), ('294,00 €', '306,00 €'), ('245,00 €', '255,00 €'), ('308,12 €', '320,12 €'),
                        ('261,20 €', '271,20 €'), ('196,00 €', '235,00 €'), ('235,20 €', '282,00 €')])


def bande_commune(a):
    a = a.replace('(abonnements-formules.md l. 39 ; abonnements.md l. 87)', '(abonnements.md l. 78)')
    a = a.replace('(abonnements.md l. 87 ; abonnements.md l. 46)', '(abonnements.md l. 41 ; abonnements.md l. 53)')
    a = a.replace('api-et-webhooks.md l. 21', 'api-et-webhooks.md l. 16')
    a = a.replace('abonnements.md l. 40)', 'abonnements.md l. 47)')
    a = a.replace('developpement.md l. 115', 'vitesse-et-tables-de-totaux.md l. 92')
    a = a.replace('« Q24.1 close le 19/12/2026 : formules, prix et options sont ceux de la page des quatre formules acceptée par '
                  'l’éditeur ;', '« Q24.1 close le 19/12/2026 : les prix et les options sont ceux acceptés par l’éditeur ;')
    a = a.replace('l’ancienne ligne Q24.1 reste telle quelle au-dessus (abonnements-formules.md l. 46)',
                  'l’ancienne ligne Q24.1 reste telle quelle au-dessus (abonnements-formules.md l. 54)')
    return a


def ico(chemin_d, taille=14):
    return ('<svg aria-hidden="true" class="i" fill="none" height="%d" stroke="currentColor" stroke-linecap="round" '
            'stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="%d"><path d="%s"></path></svg>'
            % (taille, taille, chemin_d))


AVOIR_D = ('M8.25 9.75h4.875a2.625 2.625 0 0 1 0 5.25H12M8.25 9.75 10.5 7.5M8.25 9.75 10.5 12m9-7.243V21.75l-3.75-1.5-3.75 1.5'
           '-3.75-1.5-3.75 1.5V4.757c0-1.108.806-2.057 1.907-2.185a48.507 48.507 0 0 1 11.186 0c1.1.128 1.907 1.077 1.907 2.185Z')

LIGNES_COMMISSIONS = (
    '<tr><td data-l="Facture"><b>K7Q2XD9M4PTH8WRC-000014</b><small>Avoir d’une commission remboursée · corrige la facture des '
    'commissions K7Q2XD9M4PTH8WRC-000013</small><small><a href="#" aria-label="PDF de l\'avoir d\'une commission remboursée par '
    'l\'éditeur">Télécharger le PDF</a></small></td><td data-l="Émise le">03/12/2027</td><td class="r" data-l="HT">−0,18 €'
    '<small>−0,22 € TTC</small></td><td data-l="Échéance">—</td><td data-l="État"><span class="pastille pastille--neutre">'
    + ico(AVOIR_D) + 'Avoir</span><small>Déjà remboursé par Stripe · rien à payer</small></td><td data-l="Transmission">'
    'Déposé sur la plateforme le 03/12/2027</td></tr>'
    '<tr><td data-l="Facture"><b>K7Q2XD9M4PTH8WRC-000013</b><small>Commissions de novembre 2027</small><small><a href="#" '
    'aria-label="PDF de la facture des commissions du mois">Télécharger le PDF</a></small></td><td data-l="Émise le">01/12/2027'
    '</td><td class="r" data-l="HT">10,83 €<small>12,54 € TTC</small></td><td data-l="Échéance">30/11/2027</td>'
    '<td data-l="État"><span class="pastille pastille--ok"><span class="pastille__point"></span>Payée</span><small>Retenue par '
    'Stripe sur chaque paiement</small></td><td data-l="Transmission">Déposée sur la plateforme le 01/12/2027</td></tr>')

HAUTEUR = '<style>@media (max-width:640px){main.main{max-height:%dpx;overflow:hidden}}</style>'
# la facture des deux territoires, à 390 px : chaque ligne du tableau en deux colonnes
SERRE = ('<style>@media (max-width:640px){.p24-papier table:not(.tot) tr{display:grid;grid-template-columns:1fr 1fr;gap:0 8px;'
         'padding:5px 0;font-size:11px;line-height:15px}.p24-papier table:not(.tot) td{display:block;padding:0}'
         '.p24-papier table:not(.tot) td:first-child{grid-column:1/-1}.p24-papier table:not(.tot) td::before{content:attr(data-l) " : "}'
         '.p24-papier table:not(.tot) td:first-child::before{content:none}}</style>')
STYLE_MONTANTS = ('<style>.p24-tab td.r{white-space:nowrap}@media (min-width:641px){.p24-tab td[data-l="Transmission"]'
                  '{min-width:150px}}@media (max-width:640px){.p24-tab .pastille{white-space:normal}.p24-tab td>small{grid-column:2}'
                  '.fenetre__pied .bouton{flex:1 1 100%;white-space:normal;text-align:center;justify-content:center}}</style></head>')


def c8_corps(b):
    b = liste_me(b)
    return rep(b, '<tbody><tr><td data-l="Facture"><b>K7Q2XD9M4PTH8WRC-000012', '<tbody>' + LIGNES_COMMISSIONS
               + '<tr><td data-l="Facture"><b>K7Q2XD9M4PTH8WRC-000012', 1)


page('WBc-C8', c8_corps, bande_commune, tete=lambda h: rep(h, '</head>', STYLE_MONTANTS, 1))


# ------------------------------------------------------------------ C9 à C14 : fond « Abonnement » et fenêtres
BULLE = ('<details class="bulle-i"><summary class="bulle-i__bouton" aria-label="Explication : Paiement par lien">i</summary>'
         '<div class="bulle-i__texte" role="note"><p>Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des '
         'frais de Stripe.</p></div></details>')
FONCTIONS = [('TVA en temps réel', '8,00'), ('Charges', '8,00'), ('Chiffres clés', '5,00'), ('Trésorerie', '5,00'),
             ('Stockage', '5,00'), ('Devis en ligne', '8,00'), ('Comptabilité', '15,00'), ('Votre comptable', '15,00')]


def lignes_fond(jours):
    def tr(nom, petit, montant):
        return ('<tr><td data-l="Ligne"><b>%s</b>%s</td><td data-l="Jours ou nombre">%s</td><td class="r" data-l="HT prévu">%s €'
                '</td><td data-l="Taux">20 %%</td></tr>') % (nom, '<small>%s</small>' % petit if petit else '', jours, montant)
    out = tr('Forfait', 'avec Mobile Express · Paris 11e · Oberkampf, PAR · Métropole (siège) ; « Paiement par lien » compris',
             '13,00')
    out += ''.join(tr(n, '', m) for n, m in FONCTIONS)
    return out + tr('Plafond de 79 € HT par mois', 'le forfait et les huit fonctions', '−3,00')


PLACE = ('<section aria-label="Place des documents déposés" class="p24-carte"><div class="p24-carte__tete"><div class="p24-carte__id">'
         '<span class="p24-ico">' + ico('M2.25 12.75V12A2.25 2.25 0 0 1 4.5 9.75h15A2.25 2.25 0 0 1 21.75 12v.75m-8.69-6.44-2.12-2.12a1.5 '
                                        '1.5 0 0 0-1.061-.44H4.5A2.25 2.25 0 0 0 2.25 6v12a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 '
                                        '21.75 18V9a2.25 2.25 0 0 0-2.25-2.25h-5.379a1.5 1.5 0 0 1-1.06-.44Z', 22)
         + '</span><div><h2>Place des documents déposés</h2><p class="p24-sous">1,4 Go utilisés · sans limite avec « Stockage »</p>'
         '</div></div></div><p class="p24-sous">Ne comptent pas : les documents faits par PILIQI, les factures électroniques reçues '
         'et les fichiers que la loi demande, comme le livre de police.</p><p class="p24-sous">Les documents que votre comptable '
         'dépose chez vous comptent dans cette place ; ses dépôts ne sont jamais refusés.</p></section>')


def fond_abonnement(jours):
    def f(b):
        i = b.index('<section aria-label="Votre abonnement"')
        k = b.index('<section aria-label="Moyen de paiement"')
        t = b[i:k]
        t = re.sub(r'<p class="p24-sous">Formule Complète · chaque mois · [^<]*</p>',
                   lambda m: '<div class="p24-sous">Forfait et huit fonctions · chaque mois · « Paiement par lien » compris dans '
                             'le forfait ' + BULLE + '</div>', t, count=1)
        assert 'Formule Complète · chaque mois' not in t
        t = rep(t, 'HT par mois : la Complète, 79,00 € HT, avec 1 établissement, 3 comptes et 20 factures compris ; vos options : '
                   '4 établissements, 10 comptes et 180 factures en plus.',
                'HT par mois : le forfait et les huit fonctions, au plafond de 79,00 € HT, avec 1 établissement, 1 compte en plus '
                'de celui du propriétaire et 20 factures compris ; vos options : 4 établissements, 12 comptes et 180 factures en '
                'plus.', 1)
        t = rep(t, 'Changer votre formule et vos options', 'Changer vos fonctions et vos options', 1)
        t, nb = re.subn(r'<tr><td data-l="Ligne"><b>Formule Complète · avec .*?</tr>', lambda m: lignes_fond(jours), t, count=1)
        assert nb == 1
        t = rep(t, '13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 1)
        t = rep(t, '10 × 5,00 €', '12 × 5,00 €', 1)
        t = rep(t, 'data-l="HT prévu">50,00 €', 'data-l="HT prévu">60,00 €', 1)
        assert t.endswith('</section>')
        return b[:i] + t + PLACE + b[k:]
    return f


BASE_PRIX = 'abonnements-formules.md l. 55 ; l. 58 (TVA : siège pour la formule, les comptes et les factures'


def ligne_comptes(a):
    for ancien, neuf in (('dont 3 compris · 10 × 5,00 € · 50,00 €', 'dont 1 compris · 12 × 5,00 € · 60,00 €'),
                         ('(abonnements-formules.md l. 27, l. 28, l. 30 ; l. 55, l. 58)',
                          '(abonnements-formules.md l. 33, l. 55 ; abonnements.md l. 51)'),
                         ('dont 3 compris · du 01/11 au 30/11/2027 · 10 · 5,00 € · 50,00 €',
                          'dont 1 compris · du 01/11 au 30/11/2027 · 12 · 5,00 € · 60,00 €'),
                         ('(abonnements-formules.md l. 27, l. 28, l. 31 ; l. 53, l. 55, l. 58)',
                          '(abonnements-formules.md l. 33, l. 53, l. 55 ; abonnements.md l. 51)')):
        a = a.replace(ancien, neuf)
    assert 'dont 3 compris' not in a and 'l. 58' not in a, a
    return a


def bande_fenetre(a):
    a = bande_commune(a)
    a, n1 = re.subn(r'« Formule Complète · chaque mois · [^»]*» \(abonnements-formules\.md l\. 21, l\. 25, l\. 39\)',
                    'la phrase sous « Votre abonnement » dit le forfait et les huit fonctions, payés chaque mois, « Paiement par '
                    'lien » compris dans le forfait (abonnements-formules.md l. 54)', a)
    a, n2 = re.subn(r'« 245,00 € HT par mois : la Complète.*?\(Q24\.1 close\)\)',
                    'le prix dit 255,00 € HT par mois : le forfait et les huit fonctions au plafond de 79,00 € HT, 1 établissement, '
                    '1 compte en plus de celui du propriétaire et 20 factures compris, puis les options '
                    '(abonnements-formules.md l. 54)', a)
    a, n3 = re.subn(r'« Formule Complète · avec .*?; ligne placée en tête du tableau ; QM158 \(.*?territoire de chaque '
                    r'établissement en plus\)\)',
                    'en tête du tableau, une ligne pour le forfait et une par fonction, puis la ligne du plafond à −3,00 € ; QM158 '
                    '(abonnements.md l. 45 ; abonnements-formules.md l. 54)', a)
    assert (n1, n2, n3) == (1, 1, 1), (n1, n2, n3)
    a = a.replace(BASE_PRIX, 'abonnements-formules.md l. 55 ; abonnements.md l. 51 (TVA : siège pour le forfait, les fonctions, '
                             'les comptes et les factures')
    a = a.replace('(abonnements-formules.md l. 49, l. 58)', '(abonnements-formules.md l. 49 ; abonnements.md l. 51)')
    a = a.replace('(abonnements-formules.md l. 58)', '(abonnements.md l. 51)')
    a = rep(a, '« Changer votre formule et vos options » (ouvre N24.10)', '« Changer vos fonctions et vos options » (ouvre N24.10)', 1)
    return ligne_comptes(a)


def corps_decembre(b):
    b = fond_abonnement('31 jours sur 31')(b)
    return montants(b, [('245,00 €', '255,00 €'), ('42,70 €', '44,70 €'), ('287,70 €', '299,70 €'), ('308,12 €', '320,12 €')])


def corps_novembre(b):
    b = fond_abonnement('30 jours sur 30')(b)
    return montants(b, [('245,00 €', '255,00 €'), ('270,00 €', '282,00 €'), ('294,00 €', '306,00 €')])


def hauteur(h, px=4450):
    return rep(h, '</head>', HAUTEUR % px + '</head>', 1)


def hauteur_fond(h):
    return rep(hauteur(h), '</head>', STYLE_MONTANTS, 1)


for i in ('WBc-C9', 'WBc-C10', 'WBc-C11'):
    page(i, corps_decembre, bande_fenetre, tete=hauteur_fond)
for i in ('WBc-C12', 'WBc-C13', 'WBc-C14'):
    page(i, corps_novembre, bande_fenetre, tete=hauteur_fond)


# ------------------------------------------------------------------ C15 : avoir
def c15_bande(a):
    a = bande_commune(a)
    return rep(a, 'abonnements-formules.md l. 58', 'abonnements.md l. 51')


page('WBc-C15', liste_me, c15_bande)


# ------------------------------------------------------------------ C16 : facture de l'année de l'Hôtel des Tilleuls
def c16_corps(b):
    b = montants(b, [('7,27 €', '10,90 €'), ('8,72 €', '13,08 €')])

    def tr(nom, petit, qte, montant):
        return ('<tr><td data-l="Ligne"><b>%s</b>%s</td><td data-l="Quantité × prix HT">%s</td><td class="r" data-l="Montant HT">'
                '%s</td><td data-l="Taux ou mention">20 %%</td></tr>') % (
                    nom, '<br/><span class="gr">%s</span>' % petit if petit else '', qte, montant)
    lignes = tr('Forfait · avec Hôtel des Tilleuls', 'HTL · Métropole (siège) ; « Paiement par lien » compris', '12 mois × 13,00 €',
                '<span class="gr">au total ci-dessous</span>')
    lignes += ''.join(tr(n, '', '12 mois × %s €' % m, '<span class="gr">au total ci-dessous</span>') for n, m in FONCTIONS)
    lignes += tr('Plafond de 79 € HT par mois', 'en déduction : le forfait et les huit fonctions ne dépassent jamais ce prix',
                 '12 mois', '<span class="gr">au total ci-dessous</span>')
    lignes += tr('Forfait et huit fonctions, au plafond', '', '12 mois × 79,00 €', '948,00 €')
    b, nb = re.subn(r'<tr><td data-l="Ligne"><b>Formule Complète · avec .*?</tr>', lambda m: lignes, b, count=1)
    assert nb == 1
    return b


page('WBc-C16', c16_corps,
     lambda a: rep(a, 'abonnements-formules.md l. 54, l. 57, l. 58',
                   'abonnements-formules.md l. 54, l. 57 ; abonnements.md l. 51', 1))


# ------------------------------------------------------------------ C17 : facture de novembre, deux territoires
def lignes_pdf():
    def tr(nom, petit, prix, montant):
        return ('<tr><td data-l="Ligne"><b>%s</b>%s</td><td data-l="Période">du 01/11 au 30/11/2027</td><td data-l="Jours ou nombre">'
                '30 sur 30</td><td class="r" data-l="Prix HT">%s €</td><td class="r" data-l="Montant HT">%s €</td>'
                '<td data-l="Taux ou mention">20 %%</td></tr>') % (
                    nom, '<br/><span class="gr">%s</span>' % petit if petit else '', prix, montant)
    out = tr('Forfait · avec Mobile Express · Paris 11e · Oberkampf', 'PAR · Métropole (siège) ; « Paiement par lien » compris',
             '13,00', '13,00')
    out += ''.join(tr(n, '', m, m) for n, m in FONCTIONS)
    return out + tr('Plafond de 79 € HT par mois', 'le forfait et les huit fonctions', '−3,00', '−3,00')


def c17_corps(b):
    i = b.index('<div class="p24-papier">')
    liste, pdf = b[:i], b[i:]
    liste = liste_me(liste)
    pdf, nb = re.subn(r'<tr><td data-l="Ligne"><b>Formule Complète · avec .*?</tr>', lambda m: lignes_pdf(), pdf, count=1)
    assert nb == 1
    pdf = rep(pdf, '13 comptes, dont 3 compris', '13 comptes, dont 1 compris', 1)
    pdf = rep(pdf, '<td data-l="Jours ou nombre">10</td><td class="r" data-l="Prix HT">5,00 €</td><td class="r" '
                   'data-l="Montant HT">50,00 €</td>',
              '<td data-l="Jours ou nombre">12</td><td class="r" data-l="Prix HT">5,00 €</td><td class="r" data-l="Montant HT">'
              '60,00 €</td>', 1)
    pdf = montants(pdf, [('229,20 €', '239,20 €'), ('45,84 €', '47,84 €'), ('261,20 €', '271,20 €'), ('308,12 €', '320,12 €')])
    return liste + pdf


def c17_bande(a):
    a = bande_commune(a)
    a, n1 = re.subn(r'« Formule Complète · avec .*?; ligne placée en tête \(.*?territoire de chaque établissement en plus\)\)',
                    'en tête, une ligne pour le forfait et une par fonction, puis la ligne du plafond à −3,00 € '
                    '(abonnements.md l. 45 ; abonnements-formules.md l. 54)', a)
    assert n1 == 1
    a = a.replace(BASE_PRIX, 'abonnements-formules.md l. 55 ; abonnements.md l. 51 (TVA : siège pour le forfait, les fonctions, '
                             'les comptes et les factures')
    a = a.replace('abonnements-formules.md l. 58', 'abonnements.md l. 51')
    return ligne_comptes(a)


page('WBc-C17', c17_corps, c17_bande, tete=lambda h: hauteur(rep(h, '</head>', SERRE + '</head>', 1), 4050))


# ------------------------------------------------------------------ C18, C19
def c18_corps(b):
    return montants(b, [('Factures au-delà du nombre choisi, novembre 2027', 'Factures au-delà du nombre de l’année, novembre 2027'),
                        ('27 factures pour 20', '251 factures de l’année pour 240, dont 4 facturées en octobre'),
                        ('7,27 €', '10,90 €'), ('8,72 €', '13,08 €')])


page('WBc-C18', c18_corps)
page('WBc-C19', lambda b: montants(b, [('<span class="gr">de 20 à 40 par mois</span>', '<span class="gr">de 20 à 50 par mois</span>'),
                                       ('40,80 € pour un an', '61,20 € pour un an'), ('7,27 €', '10,90 €'), ('1,45 €', '2,18 €'),
                                       ('8,72 €', '13,08 €')]))


# ------------------------------------------------------------------ paiements de novembre 2027 (données fixes, questions.md Q39)
ETAB = {'PAR': ('Mobile Express · Paris 11e · Oberkampf', '20'), 'MTR': ('Mobile Express · Montreuil · Croix-de-Chavaux', '20'),
        'VIN': ('Mobile Express · Vincennes · Château', '20'), 'CRS': ('Mobile Express · Créteil · Soleil', '20'),
        'SDE': ('Mobile Express · Saint-Denis · Centre', '8,5'), 'CAY': ('Mobile Express · Cayenne · Centre', '0')}
# jour de novembre et code, dans l'ordre des paiements ; la 27e ligne est à Montreuil (PS-7Q2F-0A27)
JOURS = """01 PAR|01 MTR|02 VIN|02 CAY|03 PAR|03 CRS|04 MTR|04 PAR|05 VIN|06 PAR|06 MTR|07 CRS|08 PAR|08 VIN|09 CAY|09 MTR|10 PAR
|10 CRS|11 VIN|11 PAR|12 SDE|12 MTR|13 PAR|13 VIN|13 SDE|14 PAR|14 MTR|15 SDE|15 CRS|16 CAY|16 MTR|17 PAR|17 VIN|18 SDE|18 MTR
|19 PAR|19 SDE|20 CRS|20 VIN|21 MTR|22 SDE|22 PAR|23 CAY|23 MTR|24 SDE|25 CRS|25 VIN|26 SDE|26 MTR|27 SDE|27 PAR|28 PAR|28 VIN
|29 SDE|29 MTR|30 CAY|30 CRS""".replace('\n', '').split('|')
JOURS[22], JOURS[42] = '13 CAY', '23 PAR'  # le paiement PS-7Q2F-0A27 porte 0,18 € (ME-AVOIR-COM)


def paiements():
    lst = [(j.split()[0], j.split()[1]) for j in JOURS]
    assert len(lst) == 57
    nb = {k: sum(1 for _, c in lst if c == k) for k in ETAB}
    assert sum(nb[k] for k in ('PAR', 'MTR', 'VIN', 'CRS')) == 42 and nb['SDE'] == 10 and nb['CAY'] == 5, nb
    refs, a, b = [], 0, 13
    for i, (jour, code) in enumerate(lst):
        if jour >= '28':
            b += 1
            refs.append('PS-7Q2F-0B%02d' % b)
        else:
            a += 1
            refs.append('PS-7Q2F-0A%02d' % a)
    assert lst[26] == ('14', 'MTR') and refs[26] == 'PS-7Q2F-0A27' and 'PS-7Q2F-0B14' in refs and 'PS-7Q2F-0B15' in refs
    ht_taux = {'20': (770, 924), '8,5': (203, 220), '0': (110, 110)}
    retenu = {k: 0 for k in ht_taux}
    cumul = {k: 0 for k in ht_taux}
    out = []
    for (jour, code), ref in zip(lst, refs):
        nom, taux = ETAB[code]
        ht, r = ht_taux[taux]
        retenu[taux] += 22
        c = (2 * ht * retenu[taux] + r) // (2 * r)
        out.append((jour + '/11/2027', nom, code, ref, taux, c - cumul[taux]))
        cumul[taux] = c
    assert cumul == {'20': 770, '8,5': 203, '0': 110}, cumul
    compte = {}
    for x in out:
        compte[(x[4], x[5])] = compte.get((x[4], x[5]), 0) + 1
    assert out[26][3] == 'PS-7Q2F-0A27' and out[26][5] == 18, out[26]
    assert compte == {('20', 18): 28, ('20', 19): 14, ('8,5', 20): 7, ('8,5', 21): 3, ('0', 22): 5}, compte
    return out


PRIX = {'20': '0,183333 €', '8,5': '0,202765 €', '0': '0,220000 €'}
TAUX = {'20': '20 %', '8,5': '8,5 %', '0': 'TVA non applicable'}
STYLE_COM = ('<style>.p24-papier table.com{font-size:12px}.p24-papier table.com td{white-space:nowrap;padding-left:4px;'
             'padding-right:4px}.p24-papier table.com th{padding-left:4px;padding-right:4px}'
             '.p24-papier table.com td.etab{white-space:normal}@media (min-width:641px){.p24-papier table.com td.etab{min-width:190px}'
             '.fenetre.fenetre--large{width:min(960px,calc(100vw - 32px));max-width:960px}}'
             '@media (max-width:640px){.p24-papier table.com tr{display:flex;flex-wrap:wrap;gap:0 8px;padding:5px 0;font-size:11px;line-height:15px}'
             '.p24-papier table.com td{display:block;padding:0}.p24-papier table.com td::before{content:none}'
             '.p24-papier table.com td.etab{flex-basis:100%}.p24-papier table.com td.q::after{content:" ×"}'
             '.p24-papier table.com td.m::before{content:"HT ";color:#4b5565;font-weight:600}}</style></head>')


def table_paiements(lignes, signe=''):
    out = ('<table class="com"><thead><tr><th>Date du paiement</th><th>Établissement</th><th>Référence PILIQI</th><th class="r">Qté'
           '</th><th class="r">Prix unitaire HT</th><th class="r">Montant HT</th><th>Taux</th></tr></thead><tbody>')
    for date, nom, code, ref, taux, cents in lignes:
        out += ('<tr><td data-l="Date">%s</td><td class="etab" data-l="Établissement">%s <span class="gr">%s</span></td>'
                '<td data-l="Référence PILIQI">%s</td><td class="r q" data-l="Qté">1</td><td class="r" data-l="Prix unitaire HT">'
                '%s%s</td><td class="r m" data-l="Montant HT">%s0,%02d €</td><td data-l="Taux">%s</td></tr>') % (
                    date, nom, code, ref, signe, PRIX[taux], signe, cents, TAUX[taux])
    return out + '</tbody></table>'


EDITEUR = ('<div class="ent"><div><b><span class="a-remplir">[Dénomination de l’éditeur]</span></b><span class="a-remplir">[forme]'
           '</span>, capital <span class="a-remplir">[capital]</span><br/><span class="a-remplir">[adresse du siège]</span><br/>'
           'SIREN <span class="a-remplir">[SIREN]</span> · RCS <span class="a-remplir">[RCS]</span><br/>N° de TVA <span '
           'class="a-remplir">[n° de TVA]</span></div><div><h2>%s</h2><p><b>n° %s</b><br/>%s</p></div></div>')
CLIENT = ('<h3>%s</h3><p><b>SAS Mobile Express</b> · SIREN 005 569 900 · N° de TVA FR07 005 569 900<br/>112 rue Oberkampf, 75011 '
          'Paris</p>')
MENTIONS = ('<p class="gr">Pénalités de retard : 3 fois le taux d’intérêt légal. Indemnité forfaitaire pour frais de recouvrement : '
            '40 €. Pas d’escompte pour paiement anticipé.</p>')


def recap(rangs, ht, tva, ttc):
    out = ('<table><thead><tr><th>Taux</th><th class="r">Paiements</th><th class="r">Total HT</th><th class="r">TVA</th>'
           '<th class="r">TTC</th></tr></thead><tbody>')
    for taux, n, h, v, t in rangs:
        out += ('<tr><td data-l="Taux">%s</td><td class="r" data-l="Paiements">%s</td><td class="r" data-l="Total HT">%s</td>'
                '<td class="r" data-l="TVA">%s</td><td class="r" data-l="TTC">%s</td></tr>') % (taux, n, h, v, t)
    return out + ('</tbody></table><table class="tot"><tr><td>Total HT</td><td class="r">%s</td></tr><tr><td>TVA</td><td class="r">'
                  '%s</td></tr><tr class="t"><td>Total TTC</td><td class="r">%s</td></tr></table>') % (ht, tva, ttc)


def reglement(echeance, somme):
    return ('<h3>Règlement</h3><p><b>Retenu par Stripe : %s</b><br/>Facture payée : Stripe a retenu la commission sur chaque '
            'paiement. Montant à payer : 0,00 € · échéance : %s, jour de la dernière retenue.</p>') % (somme, echeance)


def pied(phrase):
    return '<div class="pied"><span>%s</span><span>Page 1 sur 1</span></div>' % phrase


def corps_facture_commissions():
    return (EDITEUR % ('Facture', 'K7Q2XD9M4PTH8WRC-000013', 'Date d’émission : 01/12/2027<br/>Échéance : 30/11/2027')
            + CLIENT % 'Facturé à'
            + '<h3>Prestations de services</h3><p>Commissions des paiements en ligne de novembre 2027 · date de chaque prestation : '
              'celle du paiement</p>'
            + table_paiements(paiements())
            + '<h3>Récapitulatif par taux</h3>'
            + recap([('20 %', '42', '7,70 €', '1,54 €', '9,24 €'), ('8,5 %', '10', '2,03 €', '0,17 €', '2,20 €'),
                     ('TVA non applicable, art. L. 211-92 du CIBS', '5', '1,10 €', '0,00 €', '1,10 €')], '10,83 €', '1,71 €',
                    '12,54 €')
            + reglement('30/11/2027', '12,54 €') + MENTIONS
            + pied('Facture déposée sur la plateforme agréée de l’éditeur le 01/12/2027 · empreinte SHA-256 4b7e…19ac'))


def corps_facture_complementaire():
    ligne = [('30/11/2027', ETAB['MTR'][0], 'MTR', 'PS-7Q2F-0B40', '20', 18)]
    return (EDITEUR % ('Facture', 'K7Q2XD9M4PTH8WRC-000015', 'Date d’émission : 08/12/2027<br/>Échéance : 30/11/2027')
            + CLIENT % 'Facturé à'
            + '<h3>Facture complémentaire des commissions de novembre 2027</h3><p>Prestations de services · commission trouvée après '
              'la facture du mois ; date de la prestation : celle du paiement</p>'
            + table_paiements(ligne)
            + '<h3>Récapitulatif par taux</h3>'
            + recap([('20 %', '1', '0,18 €', '0,04 €', '0,22 €')], '0,18 €', '0,04 €', '0,22 €')
            + reglement('30/11/2027', '0,22 €') + MENTIONS
            + pied('Facture déposée sur la plateforme agréée de l’éditeur le 08/12/2027 · empreinte SHA-256 a12f…7d30'))


def corps_avoir_commission():
    ligne = [('14/11/2027', ETAB['MTR'][0], 'MTR', 'PS-7Q2F-0A27', '20', 18)]
    return (EDITEUR % ('Avoir', 'K7Q2XD9M4PTH8WRC-000014', 'Date d’émission : 03/12/2027<br/>Corrige la facture des commissions de '
                       'novembre 2027 n° K7Q2XD9M4PTH8WRC-000013 du 01/12/2027')
            + CLIENT % 'Adressé à'
            + '<h3>Prestations de services</h3><p>Commission du paiement PS-7Q2F-0A27, remboursée par l’éditeur chez Stripe le '
              '02/12/2027</p>'
            + table_paiements(ligne, '−')
            + '<table class="tot"><tr><td>Total HT</td><td class="r">−0,18 €</td></tr><tr><td>TVA à 20 %</td><td class="r">−0,04 €'
              '</td></tr><tr class="t"><td>Total TTC</td><td class="r">−0,22 €</td></tr></table>'
            + '<h3>Remboursement</h3><p><b>Déjà remboursé par Stripe : 0,22 €</b><br/>Rien à payer ; cet avoir ne laisse aucun '
              'crédit.</p>'
            + pied('Avoir déposé sur la plateforme agréée de l’éditeur le 03/12/2027 · empreinte SHA-256 c39d…5e21'))


def bande_nouvelle(a, lignes):
    i = a.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    j = a.index('</ul></aside>')
    return a[:i] + ''.join(lignes) + a[j:]


def li(texte):
    return '<li><b>Ajout</b> · %s</li>' % texte


def li_nouveau(texte):
    return '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s</li>' % texte


def nouvel_ecran(chemin, modele, titre, corps, lignes, main=None):
    s = open(EC + modele, encoding='utf-8').read()
    h, a, b = couper(s)
    h, nb = re.subn(r'<title>[^<]*</title>', '<title>%s · PILIQI</title>' % titre, h, count=1)
    assert nb == 1
    h = rep(h, '</head>', STYLE_COM, 1)
    if 'max-height:7000px' not in h:
        h = hauteur(h, 7000)
    a = bande_nouvelle(a, lignes)
    if main:
        autre = open(EC + main, encoding='utf-8').read()
        x = autre[autre.index('<main'):autre.index('</main>')]
        b = b[:b.index('<main')] + x + b[b.index('</main>'):]
        h = rep(h, '</head>', STYLE_MONTANTS, 1)
    b, nb = re.subn(r'(<p class="fenetre__sous-titre">)[^<]*(</p>)', lambda m: m.group(1) + titre + m.group(2), b, count=1)
    assert nb == 1
    i = b.index('<div class="p24-papier">') + len('<div class="p24-papier">')
    j = b.index('</div><div class="fenetre__pied">')
    b = b[:i] + corps + b[j:]
    ecrire(chemin, h + a + b)


nouvel_ecran(
    'images-module-24/N24.6-facture-des-commissions.html', E['WBc-C17']['chemin'],
    'Facture des commissions de novembre 2027', corps_facture_commissions(), [
        li_nouveau('PDF de la facture des commissions du mois : la facture K7Q2XD9M4PTH8WRC-000013 du 01/12/2027, à part de la '
                   'facture d’abonnement, ouverte depuis sa ligne de « Factures de PILIQI » (commission-paiement-en-ligne.md '
                   'l. 23, l. 24, l. 25).'),
        li('une ligne par paiement réussi par un lien : date, nom et code de l’établissement, référence PILIQI, jamais une '
           'référence Stripe ni un client ; quantité 1, prix unitaire HT à six décimales et montant HT, différence de deux cumuls, '
           'au taux du jour du paiement (commission-paiement-en-ligne.md l. 23, l. 24).'),
        li('récapitulatif par taux, total HT, TVA et TTC, ce TTC égal à « Retenu par Stripe » ; facture payée, montant à payer nul, '
           'échéance au jour de la dernière retenue ; jamais un montant de l’arrondi, une remise ni un remboursement '
           '(commission-paiement-en-ligne.md l. 24).'),
        li('TVA au territoire de l’établissement du paiement : 20 % en métropole, 8,5 % à Saint-Denis (La Réunion), aucune à '
           'Cayenne (Guyane), avec la mention « TVA non applicable, art. L. 211-92 du CIBS » (commission-paiement-en-ligne.md '
           'l. 25).'),
        li('état vide : un mois sans commission n’a pas de facture (commission-paiement-en-ligne.md l. 23).'),
        li('état refus : un autre compte lit « Cette page n’est pas ouverte à votre compte. » (abonnements.md l. 37).'),
        '<li><b>Données fixes</b> · 57 paiements de novembre 2027 (42 à 20 %, 10 à 8,5 %, 5 sans TVA), leurs dates et références '
        'inventées ; éditeur entre crochets ; empreinte fictive (questions.md Q39).</li>',
    ], main=E['WBc-C8']['chemin'])

nouvel_ecran(
    'images-module-24/N24.6-facture-complementaire-des-commissions.html', E['WBc-C17']['chemin'],
    'Facture complémentaire des commissions de novembre 2027', corps_facture_complementaire(), [
        li_nouveau('PDF de la facture complémentaire des commissions : la facture K7Q2XD9M4PTH8WRC-000015 du 08/12/2027 porte la '
                   'seule commission trouvée après la facture du mois (commission-paiement-en-ligne.md l. 23, l. 24).'),
        li('émise dès la nuit qui trouve la commission, déjà payée, au même calcul : une ligne, son récapitulatif par taux et '
           '« Retenu par Stripe », égal au TTC (commission-paiement-en-ligne.md l. 23, l. 24).'),
        li('état refus : un autre compte lit « Cette page n’est pas ouverte à votre compte. » (abonnements.md l. 37).'),
        '<li><b>Données fixes</b> · le paiement du 30/11/2027 à Montreuil et sa référence sont inventés ; cette pièce, postérieure '
        'aux listes de la maquette, ne figure dans aucune (questions.md Q73).</li>',
    ])

nouvel_ecran(
    'images-module-24/N24.6-avoir-d-une-commission-remboursee.html', E['WBc-C15']['chemin'],
    'Avoir d’une commission remboursée', corps_avoir_commission(), [
        li_nouveau('PDF de l’avoir d’une commission remboursée par l’éditeur : l’avoir K7Q2XD9M4PTH8WRC-000014 du 03/12/2027, qui '
                   'cite la facture des commissions de novembre 2027 (commission-paiement-en-ligne.md l. 30, l. 38 ; '
                   'abonnements.md l. 50).'),
        li('une ligne par commission remboursée, au taux de sa facture, pour le montant remboursé, TVA comprise ; la référence '
           'PILIQI du paiement, jamais une référence de Stripe (commission-paiement-en-ligne.md l. 30).'),
        li('déjà remboursé par Stripe : ni rien à payer, ni crédit laissé (abonnements.md l. 50).'),
        li('état refus : un autre compte lit « Cette page n’est pas ouverte à votre compte. » (abonnements.md l. 37).'),
        '<li><b>Données fixes</b> · le remboursement du 02/12/2027 et le paiement PS-7Q2F-0A27 de Montreuil sont inventés '
        '(questions.md Q73).</li>',
    ])
print('fait')

import re, html
from bs4 import BeautifulSoup
from lib import *

def tx(x):
    return norm(x.get_text(' ')) if x is not None else ''

def inner(x):
    return x.decode_contents()

def e(t):
    return html.escape(t, quote=False)

def parse(old):
    soup = BeautifulSoup('<div id="w">' + old + '</div>', 'html.parser')
    top = soup.find('div', id='w')
    d = {'barre': str(top.find('div', class_='barre-outils')), 'notes_libres': []}
    for ch in top.find_all(recursive=False):
        if ch.name == 'p' and 'note17' in ch.get('class', []):
            d['notes_libres'].append(ch)
    for sec in top.find_all('section', recursive=False):
        titre = tx(sec.find('h2'))
        if titre == 'Lettre de mission':
            ticks = [tx(li) for li in sec.find('ul', class_='ticks').find_all('li')]
            lignes = {}
            for l in sec.find_all('div', class_='ligne17'):
                sp = l.find('span')
                small = sp.find('small')
                lab = norm(''.join(t for t in sp.find_all(string=True, recursive=False)))
                droite = l.find('span', class_='ligne17__droite')
                past = droite.find('span', class_='pastille')
                lignes[lab] = {
                    'small': tx(small),
                    'pastille': tx(past) if past else '',
                    'pclasse': [c for c in past.get('class', []) if c.startswith('pastille--')][0] if past else '',
                    'boutons': [str(a) for a in droite.find_all('a')],
                }
            d['lettre'] = {'ticks': ticks, 'lignes': lignes, 'note': tx(sec.find('p', class_='note17'))}
        elif titre.startswith('Temps passé'):
            bt = sec.find('div', class_='barre-temps17')
            heures = tx(bt.find('span').find('b'))
            budget = norm(bt.find('span').get_text(' ').replace(heures, '', 1))
            pct = tx(bt.find('div', class_='jauge16').find('b'))
            largeur = bt.find('span', role='progressbar').find('span')['style']
            t = {'heures': heures, 'budget': budget, 'pct': pct, 'largeur': largeur, 'alerte': '', 'missions': [], 'mois': [], 'membres': [], 'titre_membres': '', 'bouton': '', 'pied': ''}
            al = sec.find('p', class_='note17')
            if al: t['alerte'] = tx(al)
            mode = None
            for ch in sec.find_all(recursive=False):
                if ch.name == 'p' and 'petit13' in ch.get('class', []):
                    b = ch.find('b')
                    lab = tx(b)
                    if lab == 'Par mission': mode = 'missions'
                    elif lab == 'Par mois':
                        rest = norm(ch.get_text(' ').replace('Par mois', '', 1)).strip(' ·')
                        for part in rest.split(' · '):
                            m = re.match(r'(.+?) ([\d ,]+ h)$', part.strip())
                            t['mois'].append((m.group(1), m.group(2)))
                        mode = None
                    elif lab in ('Par membre', 'Votre temps sur ce dossier'):
                        mode = 'membres'; t['titre_membres'] = lab
                    else:
                        t['pied'] = tx(ch)
                elif ch.name == 'div' and 'ligne17' in ch.get('class', []):
                    sp = ch.find('span')
                    val = tx(ch.find('span', class_='ligne17__droite'))
                    if mode == 'missions': t['missions'].append((tx(sp), val))
                    elif mode == 'membres':
                        ini = tx(sp.find('span', class_='av13'))
                        nom = norm(tx(sp).replace(ini, '', 1))
                        t['membres'].append((ini, nom, val))
                elif ch.name == 'div' and 'barre17' in ch.get('class', []):
                    t['bouton'] = str(ch.find('a'))
            d['temps'] = t
        elif titre.startswith('Honoraires'):
            tab = sec.find('div', class_='tab13')
            rows = []
            for r in tab.find_all('div', class_='tab13__ligne'):
                cells = r.find_all('div', recursive=False)
                fac = tx(cells[0]); mois = tx(cells[1]); mt = tx(cells[2])
                past = cells[3].find('span', class_='pastille')
                reste = cells[3].find('span', class_='petit13')
                rows.append((fac, mois, mt, tx(past), [c for c in past['class'] if c.startswith('pastille--')][0], tx(reste) if reste else ''))
            ps = sec.find_all('p', recursive=False)
            d['fees'] = {'intro': tx(ps[0]), 'rows': rows, 'pied': tx(ps[1])}
    return d


def chip(cls, texte):
    c = {'pastille--ok': 'chip ok s', 'pastille--attention': 'chip warn s', 'pastille--info': 'chip info s', 'pastille--neutre': 'chip s'}[cls]
    return '<span class="%s">%s</span>' % (c, e(texte))


def kvd(lab, detail, droite=''):
    return '<li class="kvd"><span class="kvd-t">%s<small>%s</small></span>%s</li>' % (e(lab), e(detail), droite)


def carte_lettre(d, nom):
    L = d['lettre']; lg = L['lignes']
    out = '<section class="card"><div class="ch"><h3>Lettre de mission</h3></div>'
    out += '<ul class="ticks">' + ''.join('<li>%s</li>' % e(t) for t in L['ticks']) + '</ul>'
    out += '<ul class="kv">'
    out += '<li><span>Honoraires</span><span>%s</span></li>' % e(lg['Honoraires']['small'])
    if 'Mandat de télétransmission' in lg:
        out += kvd('Mandat de télétransmission', lg['Mandat de télétransmission']['small'])
    l27 = lg['Lettre 2027']
    out += kvd('Lettre 2027', l27['small'], chip(l27['pclasse'], l27['pastille']))
    out += '</ul>'
    if nom in ('signee-hors', 'non-signee'):
        out += clair(L['note'])
    out += '</section>'
    return out


def clair(texte):
    return '<div class="clair"><span class="clair-k">En clair</span><span>%s</span></div>' % e(texte)


def sig(ok, nom, detail, etat):
    return '<li%s>%s<span>%s%s</span><small>%s</small></li>' % (
        ' class="ok"' if ok else '', CHECK if ok else PEN, e(nom),
        '<small class="sig-d">%s</small>' % e(detail) if detail else '', e(etat))


def carte_2028(d, variante):
    L = d['lettre']; l28 = L['lignes']['Lettre de mission 2028']
    if variante == 'signee':
        out = '<section class="card"><div class="ch"><h3>Lettre de mission 2028</h3>%s</div>' % chip(l28['pclasse'], l28['pastille'])
        out += '<ul class="sig">' + sig(True, 'Cabinet Exemple (Claire D.)', 'expert-comptable, n° d’inscription 14-0042871, tableau de l’Ordre de Lyon', 'Signée le 02/12/2027 à 16:20')
        out += sig(False, 'Le client', '', 'En attente') + '</ul>'
        out += '<div class="acts"><span class="muted small">Version 2, PDF signé disponible.</span>' + ''.join(l28['boutons']) + '</div>'
        assert 'Version 2, PDF signé disponible' in l28['small']
        out += clair(L['note']) + '</section>'
    else:
        out = '<section class="card"><div class="ch"><h3>Lettre de mission 2028</h3>%s</div>' % chip(l28['pclasse'], l28['pastille'])
        out += '<ul class="sig">' + sig(False, 'Cabinet Exemple (Claire D.)', '', 'À signer') + sig(False, 'Le client', '', 'À envoyer') + '</ul>'
        out += '<p class="muted small">%s</p>' % e(l28['small'])
        out += '<div class="acts">' + ''.join(l28['boutons']) + '</div>'
        n = d['notes_libres'][0]
        out += '<p class="note17 note17--inf">%s</p>' % e(tx(n).replace(' (voir N17.6)', ''))
        out += clair(L['note']) + '</section>'
    return out


def carte_signature_2027(d):
    L = d['lettre']; l27 = L['lignes']['Lettre 2027']
    out = '<section class="card"><div class="ch"><h3>Lettre de mission 2027</h3></div>'
    out += '<ul class="sig">' + sig(True, 'Cabinet Exemple (Claire D.)', 'expert-comptable, n° d’inscription 14-0042871', 'Signée le 12/01/2027')
    out += sig(False, 'Le client', '', 'À signer') + '</ul>'
    out += '<p class="note17 note17--att">%s</p>' % e(tx(d['notes_libres'][0]))
    out += clair(L['note']) + '</section>'
    return out


def carte_temps(d, nom):
    t = d['temps']
    warn = nom == 'au-dela'
    out = '<section class="card"><div class="ch"><h3>Temps passé en 2027</h3></div>'
    out += ('<div class="avb"><b>%s</b><span class="muted">%s</span>'
            '<span class="meter%s" role="meter" aria-label="Temps passé sur le budget" aria-valuemin="0" aria-valuemax="100" aria-valuenow="%s"><i style="%s"></i></span>'
            '<span class="muted pct">%s</span></div>') % (e(t['heures']), e(t['budget']), ' warn' if warn else '', re.sub(r'\D', '', t['pct']), t['largeur'], e(t['pct']))
    if t['alerte']:
        out += '<p class="note17 note17--att">%s</p>' % e(t['alerte'])
    out += '<p class="sous">Par mission</p><ul class="kv">' + ''.join('<li><span>%s</span><span>%s</span></li>' % (e(a), e(b)) for a, b in t['missions']) + '</ul>'
    out += '<p class="sous">Par mois</p><div class="mois-g">' + ''.join('<div><small>%s</small><b>%s</b></div>' % (e(a), e(b)) for a, b in t['mois']) + '</div>'
    out += '<p class="sous">%s</p><ul class="kv">' % e(t['titre_membres'])
    for ini, n, v in t['membres']:
        out += '<li><span class="who2">%s %s</span><span>%s</span></li>' % (av(ini), e(n), e(v))
    out += '</ul>'
    if t['bouton']:
        out += '<div class="acts">%s</div>' % t['bouton']
    out += '<p class="muted small">%s %s</p>' % (LOCK, e(t['pied']))
    out += '</section>'
    return out


def carte_fees(d):
    f = d['fees']
    out = '<section class="card"><div class="ch"><h3>Honoraires facturés</h3></div><p>%s</p>' % e(f['intro'])
    out += '<div class="tw compact"><table class="t tfac"><thead><tr><th>Facture</th><th>Mois</th><th class="num">Montant HT</th><th>État</th></tr></thead><tbody>'
    for fac, mois, mt, st, cl, reste in f['rows']:
        if ' · ' in st and not reste:
            a, b = st.split(' · ', 1)
            c = chip(cl, a) + '<small class="muted">%s</small>' % e(b)
        else:
            c = chip(cl, st)
            if reste: c += '<small class="muted">%s</small>' % e(reste)
        out += ('<tr><td data-l="Facture"><span class="mono">%s</span></td><td data-l="Mois">%s</td><td class="num" data-l="Montant HT">%s</td><td data-l="État">%s</td></tr>'
                % (e(fac), e(mois), e(mt), c))
    out += '</tbody></table></div>'
    out += '<p class="muted small">%s</p></section>' % e(f['pied'].replace(' (cabinets.md l. 92)', ''))
    assert 'cabinets.md' not in out
    return out


def refait(s, nom):
    tete, vue, queue = coupe(s)
    d = parse(vue)
    gauche = ''; droite = ''
    if 'lettre' in d:
        gauche += carte_lettre(d, nom)
        l = d['lettre']['lignes']
        if 'Lettre de mission 2028' in l:
            gauche += carte_2028(d, 'signee' if nom != 'a-signer' else 'brouillon')
        elif nom == 'non-signee':
            gauche += carte_signature_2027(d)
    if 'temps' in d: droite += carte_temps(d, nom)
    if 'fees' in d: droite += carte_fees(d)
    corps = d['barre'] + '<div class="grid g2"><div class="col">' + gauche + '</div>'
    if droite: corps += '<div class="col">' + droite + '</div>'
    corps += '</div>'
    libres = d['notes_libres']
    if nom in ('collab',):
        corps += '<p class="note17 note17--inf">%s</p>' % e(tx(libres[0]))
    vue_neuve = CSS + '<div class="tabp">' + corps + '</div>'
    return tete + vue_neuve + queue

NOMS = {
    'R17.4-mission-chef-de-mission': 'chef',
    'R17.4-mission-collaboratrice-son-temps': 'collab',
    'R17.4-mission-lettre-non-signee': 'non-signee',
    'R17.4-mission-signataire-lettre-a-signer': 'a-signer',
    'R17.4-mission-signee-hors-de-piliqi': 'signee-hors',
    'R17.4-mission-temps-au-dela-du-budget': 'au-dela',
}
SWAPS = {
    'R17.4-mission-chef-de-mission': [('(F17.12, F17.13 ; D5)', '(F17.12, F17.13 ; D5) ; la relance se fait dans l’établissement de facturation, sans rien retenir sur le dossier (cabinets.md l. 92)')],
    'R17.4-mission-signataire-lettre-a-signer': [('donnees-fixes-des-images.md l. 35).', 'donnees-fixes-des-images.md l. 35) ; la relance d’une facture se fait dans l’établissement de facturation, sans rien retenir sur le dossier (cabinets.md l. 92).')],
    'R17.4-mission-lettre-non-signee': [('le bandeau « Lettre de mission non signée', 'l’alerte « Lettre de mission non signée')],
}

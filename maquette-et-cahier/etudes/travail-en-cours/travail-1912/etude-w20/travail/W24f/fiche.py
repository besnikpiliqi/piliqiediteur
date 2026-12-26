# Fiche du dossier : lit la vue actuelle d'une page (cartes du dossier) et la redessine à la disposition du modèle.
import re
from bs4 import BeautifulSoup

CHECK = '<svg class="i" width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>'
CHECK14 = '<svg class="i" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>'
LIEN = '<svg class="i" width="13" height="13" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1.2 1.2"></path><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1.2-1.2"></path></svg>'
PHRASE = 'Identité, régimes, mission et dossier permanent, tenus à jour par l’annuaire des entreprises, la liaison Piliqi et les règles 2027.4.'

STYLE = ('<style>.tabp .chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 10px}'
         '.tabp .ccl-orig{margin:8px 0}'
         '.tabp .cases-lien{display:grid;gap:8px;margin:4px 0 10px}'
         '.tabp .et .code13{margin-right:4px}'
         '.tabp .team-l .av{flex:none}'
         '.tabp .ch h3 .bulle-i{margin-left:6px;vertical-align:middle}'
         '.tabp .gestes13{margin-top:12px}</style>')


def trouve_pile(s):
    """(début, fin) du `div.pile-cartes13` qui suit la ligne du rôle ; fin = juste après son `</div>`."""
    m = re.search(r'<p[^>]*class="roles-ici13"[^>]*>.*?</p>', s, re.S)
    assert m, 'ligne du rôle introuvable'
    m2 = re.compile(r'<div[^>]*class="pile-cartes13"[^>]*>').search(s, m.end())
    assert m2
    i = m2.start()
    depth = 0
    for t in re.finditer(r'<div\b|</div>', s[i:]):
        depth += 1 if t.group(0) == '<div' else -1
        if depth == 0:
            return i, i + t.end()
    raise AssertionError('div non fermé')


def txt(x):
    return re.sub(r'\s+', ' ', x.get_text()).strip()


def inner(x):
    return x.decode_contents()


def rangees(dl):
    out = []
    for d in dl.find_all('div', recursive=False):
        dt, dd = d.find('dt'), d.find('dd')
        out.append((inner(dt), inner(dd).replace('nombre-fixe', 'mono')))
    return out


def lis_cartes(fragment):
    soup = BeautifulSoup(fragment, 'html.parser')
    cartes = {}
    ordre = []
    for sec in soup.find_all('section', class_='carte'):
        h2 = sec.find('h2', class_='carte__titre')
        titre = ''.join(t for t in h2.find_all(string=True, recursive=False)).strip()
        assert titre not in cartes, titre
        cartes[titre] = sec
        ordre.append(titre)
    return cartes, ordre


def kv(rows):
    return '<ul class="kv">' + ''.join('<li><span>%s</span><span>%s</span></li>' % (k, v) for k, v in rows) + '</ul>'


def carte(titre, corps, tete_extra='', bulle=''):
    return '<section class="card"><div class="ch"><h3>%s%s</h3>%s</div>%s</section>' % (titre, bulle, tete_extra, corps)


def rend_identite(sec):
    h2 = sec.find('h2', class_='carte__titre')
    det = h2.find('details')
    bulle = str(det) if det else ''
    rows = rangees(sec.find('dl', class_='donnees13'))
    out = []
    for k, v in rows:
        if k == 'Dénomination':
            v = '<b>%s</b>' % v
        out.append((k, v))
    return carte('Identité', kv(out), bulle=bulle)


def rend_kv(titre, sec):
    h2 = sec.find('h2', class_='carte__titre')
    det = h2.find('details')
    return carte(titre, kv(rangees(sec.find('dl', class_='donnees13'))), bulle=str(det) if det else '')


def dedoublonne(items):
    vu, out = set(), []
    for i in items:
        if i not in vu:
            vu.add(i)
            out.append(i)
    return out


def rend_mission(sec):
    ul = sec.find('ul', class_='liste13')
    items = dedoublonne([txt(li.find('span', class_='liste13__texte')) for li in ul.find_all('li', recursive=False)])
    corps = '<ul class="ticks">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
    dl = sec.find('dl', class_='donnees13')
    if dl:
        corps += kv(rangees(dl))
    fil = sec.find('ul', class_='fil13')
    eq = []
    for li in fil.find_all('li', recursive=False):
        ini = txt(li.find('span', class_='av13'))
        nom = txt(li.find('b'))
        roles = ' · '.join(txt(r) for r in li.find_all('span', class_='role13'))
        eq.append('<li><span class="av av-cab" title="%s · %s">%s</span><span><b>%s</b><small>%s</small></span></li>' % (nom, roles, ini, nom, roles))
    corps += '<ul class="team-l">' + ''.join(eq) + '</ul>'
    return carte('Mission et équipe', corps)


def rend_lien(sec):
    ps = sec.find_all('p', class_='petit13', recursive=False)
    premier = inner(ps[0])
    assert ' · ' in premier
    puce, origine = premier.split(' · ', 1)
    corps = '<p><span class="chip ok">%s%s</span></p>' % (LIEN, puce)
    corps += '<p class="ccl-orig">%s</p>' % origine
    corps += '<p class="ccl-orig"><b>Les huit cases que la société a cochées</b></p>'
    cases = sec.find('div', class_='pile-cartes13')
    labels = cases.find_all('label', class_='case13')
    assert len(labels) == 8, len(labels)
    corps += '<div class="cases-lien">' + ''.join(str(l) for l in labels) + '</div>'
    reste = [p for p in ps[1:] if not txt(p).startswith('Les huit cases')]
    for p in reste:
        if txt(p).startswith('Les cinq partages'):
            corps += '<p class="ccl-orig"><b>Les cinq partages</b></p>'
            chips = sec.find('div', class_='chips14')
            pas = chips.find_all('span', class_='pastille', recursive=False)
            assert len(pas) == 5, len(pas)
            lst = []
            for pa in pas:
                ok = 'pastille--ok' in pa.get('class', [])
                lst.append('<span class="chip%s s">%s%s</span>' % (' ok' if ok else '', CHECK if ok else '', txt(pa)))
            corps += '<div class="chips">' + ''.join(lst) + '</div>'
        else:
            corps += '<p class="ccl-orig">%s</p>' % inner(p)
    corps += str(sec.find('div', class_='gestes13'))
    return carte('Lien avec le client', corps)


def rend_permanent(sec):
    ul = sec.find('ul', class_='liste13')
    its = []
    for li in ul.find_all('li', recursive=False):
        ic = li.find('span', class_='liste13__icone')
        assert 'liste13__icone--ok' in ic.get('class', []), ic
        its.append('<li><span class="sti ok">%s</span><div><b>%s</b></div></li>' % (CHECK14, txt(li.find('span', class_='liste13__texte'))))
    pied = txt(sec.find('p', class_='petit13'))
    m = re.fullmatch(r'(\d+) pièces sur (\d+)', pied)
    assert m, pied
    a, b = m.groups()
    chip = '<div class="cx"><span class="chip %s s">%s/%s</span></div>' % ('ok' if a == b else 'warn', a, b)
    return carte('Dossier permanent', '<ul class="ctl sm">' + ''.join(its) + '</ul>', tete_extra=chip)


def rend_obligations(sec):
    lis = []
    for e in sec.find_all('div', class_='echeance13', recursive=False):
        d = e.find('span', class_='echeance13__date').find('span')
        jour = ''.join(t for t in d.find_all(string=True, recursive=False)).strip()
        mois = txt(d.find('small'))
        t = e.find('span', class_='echeance13__texte')
        sp = t.find('span', recursive=False)
        code = sp.find('span', class_='code13')
        titre = ''.join(x for x in sp.find_all(string=True, recursive=False)).strip()
        sous = txt(t.find('small'))
        fin = e.find('span', class_='echeance13__fin')
        montant = fin.find('b')
        etat = ''.join(x for x in fin.find_all(string=True, recursive=False)).strip()
        m = re.fullmatch(r'Dans (\d+) jours?', etat)
        warn = bool(m) and int(m.group(1)) <= 14
        ea = ''
        if montant:
            ea += '<b class="amt">%s</b>' % inner(montant)
        ea += '<span class="chip%s">%s</span>' % (' warn' if warn else '', etat)
        lis.append('<li><span class="edt"><b>%s</b><small>%s</small></span><span class="et"><b>%s %s</b><small>%s</small></span><span class="ea">%s</span></li>'
                   % (jour, mois, '<span class="code13">%s</span>' % txt(code) if code else '', titre, sous, ea))
    return carte('Prochaines obligations', '<ul class="ech">' + ''.join(lis) + '</ul>')


def rend_dd16(titre, sec):
    rows = []
    for d in sec.find_all('div', class_='dd16', recursive=False):
        rows.append((inner(d.find('span')), inner(d.find('b'))))
    return carte(titre, kv(rows))


def redessine(fragment):
    cartes, ordre = lis_cartes(fragment)
    attendu = ['Identité', 'Fiscalité', 'Mission et équipe', 'Social', 'Lien avec le client', 'Comptabilité', 'Banques', 'Dossier permanent', 'Prochaines obligations']
    assert sorted(ordre) == sorted(attendu), ordre
    c = {
        'Identité': rend_identite(cartes['Identité']),
        'Fiscalité': rend_kv('Fiscalité', cartes['Fiscalité']),
        'Mission et équipe': rend_mission(cartes['Mission et équipe']),
        'Social': rend_kv('Social', cartes['Social']),
        'Lien avec le client': rend_lien(cartes['Lien avec le client']),
        'Comptabilité': rend_dd16('Comptabilité', cartes['Comptabilité']),
        'Banques': rend_dd16('Banques', cartes['Banques']),
        'Dossier permanent': rend_permanent(cartes['Dossier permanent']),
        'Prochaines obligations': rend_obligations(cartes['Prochaines obligations']),
    }
    html = STYLE + '<div class="tabp"><div class="ph2"><div><h2>Fiche du dossier</h2><p class="sub">%s</p></div></div>' % PHRASE
    html += '<div class="grid g2">' + c['Identité'] + c['Fiscalité'] + '</div>'
    html += '<div class="grid g2">' + c['Mission et équipe'] + '<div>' + c['Social'] + c['Lien avec le client'] + '</div></div>'
    html += '<div class="grid g2">' + c['Dossier permanent'] + c['Prochaines obligations'] + '</div>'
    html += '<div class="grid g2">' + c['Comptabilité'] + c['Banques'] + '</div></div>'
    return html


def refait_page(s):
    i, j = trouve_pile(s)
    return s[:i] + redessine(s[i:j]) + s[j:]

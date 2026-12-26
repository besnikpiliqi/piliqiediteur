import re, html
from bs4 import BeautifulSoup
from lib import *

def tx(x):
    return norm(x.get_text(' ')) if x is not None else ''

def e(t):
    return html.escape(t, quote=False)

LIGNE_SUSPENDUE = '<li><b>Ajout</b> · société suspendue : « Enregistrer l’estimation » et « Modifier les notes » sont refusés (cadenas), les champs restent en lecture seule ; la lecture, le suivi et les questions continuent, avec un bandeau qui dit l’état de la société (cabinet-hors-des-etablissements.md l. 33).</li>'
SWAPS = {
    'R18.1-conseil-et-is-estimation-remise': [('une nouvelle la remplacerait.', 'une nouvelle la remplacerait : les champs, les cases du taux réduit et le message sont en lecture seule, les gestes « Enregistrer l’estimation » et « Remettre au client » ne sont plus offerts, et « Préparer une nouvelle estimation » ouvre celle qui la remplace, l’ancienne restant lisible (missions-du-cabinet.md l. 45).')],
}

def titre_et_bulle(sec):
    h2 = sec.find('h2', class_='carte__titre')
    det = h2.find('details')
    bulle = str(det) if det else ''
    t = norm(''.join(x for x in h2.find_all(string=True, recursive=False)))
    return t, bulle


def classe_chip(p):
    c = [x for x in p.get('class', []) if x.startswith('pastille--')][0]
    return {'pastille--ok': 'chip ok s', 'pastille--info': 'chip info s', 'pastille--neutre': 'chip s', 'pastille--attention': 'chip warn s'}[c]


VERROU = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/></svg>'
PLUS = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4.5v15m7.5-7.5h-15"/></svg>'
SUSPENDUE = 'R18.1-onglets-societe-suspendue'

def refuse(a):
    return '<span class="geste-refuse13">%s%s</span>' % (VERROU, e(tx(a)))


def carte_estimation(sec, lecture, figee=False, refus=False):
    titre, bulle = titre_et_bulle(sec)
    out = '<section class="card"><div class="ch"><h3>%s%s</h3></div><div class="stack">' % (e(titre), bulle)
    # champs
    out += '<div class="fgrid">'
    for ch in sec.find('div', class_='grille18').find_all('div', class_='champ', recursive=False):
        lab = ch.find('label'); inp = ch.find('input')
        out += '<label class="fl" for="%s"><span>%s</span><input id="%s" type="text" value="%s"%s><small class="muted">%s</small></label>' % (
            inp['id'], e(tx(lab)), inp['id'], html.escape(inp['value']), ' readonly' if inp.has_attr('readonly') else '', e(tx(ch.find('p'))))
    out += '</div>'
    # conditions
    for p in sec.find_all('p', class_='petit13', recursive=False):
        if p.find('b') and tx(p.find('b')) == 'Conditions du taux réduit':
            out += str(p)
    cond = sec.find('div', class_='cond18')
    cs = str(cond)
    if lecture:
        cs = cs.replace('<input ', '<input disabled ')
    out += cs
    # résultats : suivre l'ordre du DOM
    out += '<div class="isres"><ul class="kv">'
    ouvert = True
    message = None
    suite = []
    for ch in cond.find_next_siblings():
        if ch.name == 'div' and 'dd16' in ch.get('class', []):
            spans = ch.find_all(['span', 'b'], recursive=False)
            lab = ch.find('span'); val = ch.find_all('b', recursive=False)[-1]
            tot = lab.find('b') is not None or tx(lab).startswith('Solde estimé')
            lab_html = lab.decode_contents()
            small = lab.find('small')
            extra = ''
            if small:
                extra = ' ' + '<small class="muted">%s</small>' % small.decode_contents()
                small.decompose()
                lab_html = lab.decode_contents().rstrip()
            lab_html = lab_html.replace('<b>', '').replace('</b>', '')
            v = val.find('b') or val
            vh = v.decode_contents()
            if not ouvert:
                out += '<ul class="kv">'; ouvert = True
            out += '<li%s><span>%s</span><b>%s%s</b></li>' % (' class="tot"' if tot else '', lab_html, vh, extra)
        elif ch.name == 'p' and 'note17' in ch.get('class', []):
            if ouvert: out += '</ul>'; ouvert = False
            out += str(ch)
        else:
            suite.append(ch)
    if ouvert: out += '</ul>'
    out += '</div>'
    for ch in suite:
        if ch.name == 'p' and 'petit13' in ch.get('class', []):
            out += '<p class="muted small">%s</p>' % ch.decode_contents()
        elif ch.name == 'div' and 'msg18' in ch.get('class', []):
            small = ch.find('small')
            aide = tx(small); small.decompose()
            b = ch.find('b'); lab = tx(b); b.decompose()
            for br in ch.find_all('br'): br.decompose()
            texte = re.sub(r'[ \t\n\r]+', ' ', ch.get_text()).strip()
            out += '<label class="fl"><span>%s</span><textarea rows="8"%s>%s</textarea><small class="muted">%s</small></label>' % (e(lab), ' readonly' if lecture else '', e(texte), e(aide))
        elif ch.name == 'div' and 'alerte' in ch.get('class', []):
            out += str(ch)
        elif ch.name == 'div' and 'barre17' in ch.get('class', []):
            if refus:
                btns = ''.join(refuse(a) for a in ch.find_all('a'))
            else:
                btns = ''.join(str(a) for a in ch.find_all('a'))
            if figee:
                out += '<div class="acts"><a class="bouton bouton--secondaire" href="#">%sPréparer une nouvelle estimation</a></div>' % PLUS
            elif btns:
                out += '<div class="acts">%s</div>' % btns
        else:
            raise AssertionError(str(ch)[:100])
    out += '</div></section>'
    return out


def carte_notes(sec, refus=False):
    titre, bulle = titre_et_bulle(sec)
    out = '<section class="card"><div class="ch"><h3>%s%s</h3></div>' % (e(titre), bulle)
    msg = sec.find('div', class_='msg18')
    champ = sec.find('div', class_='champ')
    if msg:
        small = msg.find('small'); aide = tx(small); small.decompose()
        lignes = [norm(x) for x in re.split(r'<br\s*/?>', msg.decode_contents())]
        out += '<ul class="ticks">' + ''.join('<li>%s</li>' % x.lstrip('•').strip() for x in lignes if x) + '</ul>'
        out += '<div class="clair"><span class="clair-k">En clair</span><span>%s</span></div>' % e(aide)
    else:
        lab = champ.find('label'); ta = champ.find('textarea')
        out += '<label class="fl" for="%s"><span>%s</span><textarea id="%s" rows="6">%s</textarea><small class="muted">%s</small></label>' % (
            ta['id'], e(tx(lab)), ta['id'], e(ta.get_text()), e(tx(champ.find('p'))))
    b = sec.find('div', class_='barre17')
    out += '<div class="acts">%s</div>' % ''.join((refuse(a) if refus else str(a)) for a in b.find_all('a'))
    out += '</section>'
    return out


def carte_histo(sec):
    out = '<section class="card"><div class="ch"><h3>Historique des estimations</h3></div><ul class="kv">'
    for li in sec.find('ul', class_='hist18').find_all('li', recursive=False):
        sp = li.find('span'); past = li.find('span', class_='pastille')
        small = sp.find('small'); st = small.decode_contents(); small.decompose()
        out += '<li class="kvd"><span class="kvd-t">%s<small>%s</small></span><span class="%s">%s</span></li>' % (sp.decode_contents().strip(), st, classe_chip(past), e(tx(past)))
    out += '</ul></section>'
    return out


def refait(s, nom):
    tete, vue, queue = coupe(s)
    soup = BeautifulSoup('<div id="w">' + vue + '</div>', 'html.parser')
    secs = soup.find('div', id='w').find_all('section', recursive=False)
    assert len(secs) == 3
    lecture = nom in ('R18.1-conseil-et-is-estimation-remise', 'R18.1-onglets-societe-suspendue')
    figee = nom == 'R18.1-conseil-et-is-estimation-remise'
    corps = '<div class="grid g2">' + carte_estimation(secs[0], lecture, figee, nom == SUSPENDUE) + carte_notes(secs[1], nom == SUSPENDUE) + '</div>' + carte_histo(secs[2])
    return tete + CSS + '<div class="tabp">' + corps + '</div>' + queue

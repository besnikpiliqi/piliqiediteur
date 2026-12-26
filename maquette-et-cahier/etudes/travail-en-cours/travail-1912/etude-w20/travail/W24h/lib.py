import re, os, json, html
from bs4 import BeautifulSoup
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
T = R + 'etude-w20/travail/W24h/'
AVANT = T + 'avant/'
W = R + 'etude-w20/'
LISTE = json.load(open(T + 'liste.json'))
SUFFIXES = ['-clair-1280.webp', '-sombre-1280.webp', '-clair-390.webp', '-sombre-390.webp']

L_PAGE = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'
L_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R18.2-paie-et-dsn-dsn-a-deposer refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>'

CHECK = '<svg class="i" width="12" height="12" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>'
WARN = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4 2.5 20h19z"></path><path d="M12 10v4.5M12 17.5v.5"></path></svg>'
OKI = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7"></path></svg>'
INFOI = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"></circle><path d="M12 11v5.25M12 7.75h.01"></path></svg>'
LOCK = '<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z"/></svg>'

CSS = ('<style>'
 '.tabp{min-width:0;max-width:100%}'
 '.tabp .tw .bouton{padding:5px 12px;min-height:0;font-size:13px}'
 '.tabp > .tiles,.tabp > .card,.tabp > .grid,.tabp > .ch,.tabp > .co,.tabp > .bandeau,.tabp > .etab-t{margin-bottom:16px}'
 '.tabp > .ch{margin-top:0}'
 '.tabp .etab-t{font-size:15px;font-weight:600;letter-spacing:-.01em;margin-top:6px}'
 '.tabp .etab-t .nombre-fixe{font-weight:500;color:var(--tx2)}'
 '.tabp .tile .ts{color:var(--tx3);font-size:12.5px;margin-top:4px}'
 '.tabp .kv li.kvd{align-items:flex-start}'
 '.tabp .kv li.kvd > .kvd-t{min-width:0;flex:1;text-align:left}'
 '.tabp .kv li > :last-child{flex:none;max-width:60%}'
 '.tabp .kvd-t small{display:block;color:var(--tx3);font-size:12.5px;font-weight:400;margin-top:2px}'
 '.tabp .kv li.tot{font-weight:700}'
 '.tabp .card .ch h3 .bulle-i{margin-left:6px;vertical-align:middle}'
 '.tabp .card > .note17,.tabp .card > .alerte,.tabp .card > .liste13{margin:12px 0}'
 '.tabp .card > .acts{margin-top:14px}'
 '.tabp .card > .co{margin-bottom:12px}'
 '.tabp .steps{margin:4px 0 12px}'
 '.tabp .steps li.fin .sn{background:var(--ok);border-color:var(--ok);color:#fff;box-shadow:0 0 0 4px var(--ok-s)}'
 '.tabp .steps li:not(.cur) .sl{position:static;width:auto;height:auto;clip-path:none;overflow:visible;white-space:normal}'
 '.tabp .steps li.bad .sn{background:var(--bad);border-color:var(--bad);color:var(--sf);box-shadow:0 0 0 4px var(--bad-s)}'
 '.tabp .steps li.bad::before{background:var(--bad)}'
 '.tabp .steps li.bad .sl{color:var(--bad)}'
 '.tabp .tw{margin:0}'
 '.tabp .tw .t{width:100%;border-collapse:collapse}'
 '.tabp .tw .t th,.tabp .tw .t td{padding:8px 8px;font-size:13px}'
 '.tabp .tw .t th{white-space:normal;vertical-align:bottom;line-height:1.25}'
 '.tabp .tw .t td.num,.tabp .tw .t th.num{white-space:nowrap}'
 '.tabp .tw .t td .chip{white-space:nowrap}'
 '.tabp .tw .t td small.blk{display:block;margin-top:2px;font-size:12px}'
 '.tabp .tw .t td.act{text-align:right;white-space:nowrap}'
 '.tabp .tw .t tfoot td{background:var(--sf2)}'
 '.tabp .tw.var .t th,.tabp .tw.var .t td{padding:7px 6px;font-size:12.5px}'
 '.tabp .tw.var .t td small.blk{font-size:11.5px}'
 '.tabp .card > .tw{margin-top:10px}'
 '.tabp .sec-note{display:flex;gap:10px;align-items:flex-start}'
 '.tabp .geste-refuse13{display:inline-flex;align-items:center;gap:6px}'
 '.tabp .refus{display:flex;flex-wrap:wrap;gap:8px;align-items:center}'
 '.tabp .refus-t{font-size:12.5px;color:var(--tx3)}'
 '</style>')


def coupe(s):
    m = re.search(r'<p class="roles-ici13">.*?</p>', s, re.S)
    assert m
    k = s.rindex('</div></main>')
    return s[:m.end()], s[m.end():k], s[k:]


def edite_bande(s, li, swaps=()):
    a0 = s.index('<aside'); a1 = s.index('</aside>')
    band = s[a0:a1]
    i = band.index('<li>')
    band = band[:i] + li + band[i:]
    for old, new in swaps:
        assert band.count(old) == 1, old
        band = band.replace(old, new)
    return s[:a0] + band + s[a1:]


def inner(el):
    return ''.join(str(c) for c in el.contents)


def soup_of(t):
    return BeautifulSoup(t, 'html.parser')


PAST = {'attention': 'warn', 'ok': 'ok', 'danger': 'bad', 'info': 'info', 'gris': ''}


def chipify(h):
    def f(m):
        cls = PAST.get(m.group(1), '')
        return '<span class="chip %s s">%s</span>' % (cls, m.group(2))
    h = re.sub(r'<span class="pastille pastille--(\w+)"><span class="pastille__point"></span>(.*?)</span>', f, h)
    return h.replace('chip  s', 'chip s')


def chiffres(t):
    """liste (libellé, valeur, détail) des tuiles d'une page."""
    return re.findall(r'<span class="chiffre__libelle">(.*?)</span><span class="chiffre__valeur">(.*?)</span><span class="chiffre__detail">(.*?)</span>', t)


def tiles(items):
    out = '<div class="tiles">'
    for lib, val, det in items:
        out += '<div class="tile"><div class="tl">%s</div><div class="tv">%s</div>%s</div>' % (lib, val, ('<div class="ts">%s</div>' % det) if det else '')
    return out + '</div>'


def steps(items):
    out = '<ol class="steps">'
    for i, (cls, lab) in enumerate(items, 1):
        if 'done' in cls.split() and 'fin' not in cls.split():
            sn = CHECK
        elif 'fin' in cls.split():
            sn = CHECK
        else:
            sn = str(i)
        out += '<li class="%s"><span class="sn">%s</span><span class="sl">%s</span></li>' % (cls, sn, lab)
    return out + '</ol>'


def section_by_title(soup, start):
    for sec in soup.find_all('section', class_='carte'):
        h = sec.find('h2', class_='carte__titre')
        if h and h.get_text().strip().startswith(start):
            return sec
    raise KeyError(start)


def title_html(sec):
    h = sec.find('h2', class_='carte__titre')
    for sv in h.find_all('svg', recursive=False):
        sv.decompose()
    return inner(h)


def lignes(sec):
    return sec.find_all('div', class_='ligne17', recursive=False)


def li_of(l):
    spans = l.find_all('span', recursive=False)
    left, right = spans[0], spans[1]
    small = left.find('small')
    sm = ''
    if small:
        sm = str(small)
        small.extract()
    lh = inner(left)
    rh = chipify(inner(right))
    tot = '<b>' in rh
    if sm:
        return '<li class="kvd%s"><span class="kvd-t">%s%s</span><span>%s</span></li>' % (' tot' if tot else '', lh, sm, rh)
    return '<li%s><span>%s</span><span>%s</span></li>' % (' class="tot"' if tot else '', lh, rh)


def kv(lis):
    return '<ul class="kv">%s</ul>' % ''.join(lis)


def notes(sec):
    return [str(p) for p in sec.find_all('p', class_='note17', recursive=False)]


def buttons(sec):
    return [str(a) for a in sec.find_all('a', class_='bouton')]


def acts(btns):
    return '<div class="acts">%s</div>' % ''.join(btns) if btns else ''


def card(title, body, cls='card'):
    return '<section class="%s"><div class="ch"><h3>%s</h3></div>%s</section>' % (cls, title, body)


def table_of(div, tw_cls='tw', tcls='t'):
    """convertit un tableau tab13 en table du modèle."""
    heads = div.find('div', class_='tab13__tete').find_all('span', recursive=False)
    ths = ''
    cl = []
    for h in heads:
        num = 'r' in (h.get('class') or [])
        cl.append(num)
        ths += '<th%s>%s</th>' % (' class="num"' if num else '', inner(h))
    body = ''
    foot = ''
    for lg in div.find_all('div', class_='tab13__ligne', recursive=False):
        grise = 'tab13__ligne--grise' in lg['class']
        tds = ''
        for i, c in enumerate(lg.find_all('div', recursive=False)):
            h = inner(c)
            h = re.sub(r'<span><b style="font-weight:600">(.*?)</b><span class="petit13">(.*?)</span></span>', r'<b>\1</b><small class="blk muted">\2</small>', h)
            h = re.sub(r'<b style="font-weight:600">(.*?)</b>', r'<b>\1</b>', h)
            h = re.sub(r'<span class="monnaie14 gris14">(.*?)</span>', r'<span class="muted">\1</span>', h)
            h = re.sub(r'<span class="monnaie14">(.*?)</span>', r'\1', h)
            h = chipify(h)
            cls = ''
            if cl[i]: cls = ' class="num"'
            elif 'bouton' in h: cls = ' class="act"'
            dl = c.get('data-l', '')
            tds += '<td%s%s>%s</td>' % (cls, (' data-l="%s"' % dl) if dl else '', h)
        if grise: foot += '<tr>%s</tr>' % tds
        else: body += '<tr>%s</tr>' % tds
    return '<div class="%s"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody>%s</table></div>' % (tw_cls, tcls, ths, body, ('<tfoot>%s</tfoot>' % foot) if foot else '')


def refuse(label, why):
    return '<span class="geste-refuse13">%s%s</span>' % (LOCK.replace('width="20" height="20"', 'width="16" height="16"'), label)


def norm(t):
    return re.sub(r'[\s\u00a0\u202f]+', ' ', t).strip()

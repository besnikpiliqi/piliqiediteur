"""Compte, dans l'écran d'une page (hors annotation, script, style, svg, title), les textes donnés. Lecture seule."""
import re
import sys
import html


def norm(s):
    s = s.replace('\u00a0', ' ').replace('\u202f', ' ').replace("'", '’').replace('·', ' ')
    return re.sub(r'\s+', ' ', s).strip()


def ecran(t):
    t = re.sub(r'<aside\b[^>]*class="annotation"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    for b in ('script', 'style', 'svg', 'title'):
        t = re.sub(r'<%s\b.*?</%s>' % (b, b), ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return norm(html.unescape(t))


def compte(x, e):
    x = norm(x)
    return len(re.findall(r'(?<![\w])' + re.escape(x) + r'(?![\w])', e))


page = sys.argv[1]
e = ecran(open(page, encoding='utf-8').read())
for x in sys.argv[2:]:
    print('%3d  %s' % (compte(x, e), x))

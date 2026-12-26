"""Compare deux maquettes cliquables de la partie 23, bouton par bouton.
Usage : python3 -I comparer.py <dossier A> <dossier B> <sortie.md>"""
import html.parser, os, re, sys, collections, json

def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()

def cle_page(nom):
    nom = os.path.basename(nom)
    nom = re.sub(r'^images-module-23-', '', nom)
    return nom

class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []      # éléments cliquables ouverts
        self.items = []
        self.saut = 0       # dans <details> de notes, <script>, <style>
        self.tags = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style'):
            self.saut += 1
        if tag in ('a', 'button'):
            self.pile.append({'tag': tag, 'href': a.get('href'), 'title': a.get('title') or '', 'disabled': 'disabled' in a or a.get('aria-disabled') == 'true',
                              'cls': a.get('class') or '', 'aria': a.get('aria-label') or '', 'texte': ''})
        self.tags.append(tag)
    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.saut = max(0, self.saut - 1)
        if tag in ('a', 'button') and self.pile:
            e = self.pile.pop()
            e['texte'] = norm(e['texte']) or norm(e['aria']) or norm(e['title'])
            if self.pile:
                # élément cliquable dans un autre (bouton enveloppé d'un lien) : un seul geste, celui du dehors
                par = self.pile[-1]
                if not par['href'] and e['href']:
                    par['href'] = e['href']
                par['title'] = par['title'] or e['title']
                par['cls'] = (par['cls'] + ' ' + e['cls']).strip()
                par['disabled'] = par['disabled'] or e['disabled']
                par['aria'] = par['aria'] or e['aria']
            else:
                self.items.append(e)
    def handle_data(self, d):
        if self.saut:
            return
        for e in self.pile:
            e['texte'] += ' ' + d

def classe(e, noms):
    h = e['href'] or ''
    t = (e['title'] + ' ' + e['cls']).lower()
    if h and not h.startswith('#') and not h.startswith('javascript'):
        b = cle_page(h.split('#')[0].split('?')[0])
        if b.endswith('.html'):
            if b == 'index.html':
                return 'index'
            return 'lien:' + b if b in noms else 'lien-hors-dossier:' + b
    if 'hors' in t:
        return 'hors'
    if 'dessiner' in t:
        return 'a-dessiner'
    if e['disabled'] or 'désactiv' in t:
        return 'desactive'
    return 'sans-lien'

def lire(dos):
    pages = {}
    for f in sorted(os.listdir(dos)):
        if not f.endswith('.html') or f == 'index.html':
            continue
        p = P()
        p.feed(open(os.path.join(dos, f), encoding='utf-8').read())
        pages[cle_page(f)] = p.items
    noms = set(pages)
    res = {}
    for k, items in pages.items():
        vus = collections.Counter()
        l = []
        for e in items:
            if not e['texte'] or 'Notes du dessin' in e['texte'] or e['texte'].startswith('←') or e['texte'].startswith('↩'):
                continue
            vus[e['texte']] += 1
            l.append(((e['texte'], vus[e['texte']]), classe(e, noms)))
        res[k] = l
    return res

A, B, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
a, b = lire(A), lire(B)
communes = sorted(set(a) & set(b))
lignes = []
compte = collections.Counter()
ecarts = []
for k in communes:
    da, db = dict(a[k]), dict(b[k])
    for cle in sorted(set(da) | set(db), key=lambda c: (c[0], c[1])):
        ca, cb = da.get(cle, '(absent)'), db.get(cle, '(absent)')
        compte['total'] += 1
        if ca == cb:
            compte['pareil'] += 1
            if ca.startswith('lien:'):
                compte['meme-lien'] += 1
        else:
            sorte = 'cible différente' if ca.startswith('lien:') and cb.startswith('lien:') else 'traitement différent'
            compte[sorte] += 1
            ecarts.append((k, cle[0], cle[1], ca, cb, sorte))
out = ['# Comparaison bouton par bouton', '', 'A = %s' % A, 'B = %s' % B, '',
       'Pages : A %d, B %d, communes %d ; seulement A : %s ; seulement B : %s' % (len(a), len(b), len(communes), ', '.join(sorted(set(a) - set(b))) or '—', ', '.join(sorted(set(b) - set(a))) or '—'), '',
       'Éléments comparés : %(total)d ; pareils : %(pareil)d (dont même lien : %(meme-lien)d) ; cible différente : %(cible différente)d ; traitement différent : %(traitement différent)d' % collections.defaultdict(int, compte), '',
       '| Page | Bouton | n° | A | B | Écart |', '|---|---|---|---|---|---|']
for k, t, n, ca, cb, s in ecarts:
    out.append('| %s | %s | %d | %s | %s | %s |' % (k, t.replace('|', '/')[:70], n, ca, cb, s))
open(sortie, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[5]); print(out[7])

"""Relevé des barres d'onglets du dossier dans la maquette (module commun à onglets.py et à la porte)."""
import os, re, json, sys
from html.parser import HTMLParser

# W26_EC : autre racine des pages, pour un essai sur une copie (par défaut, la maquette)
EC = os.environ.get('W26_EC') or '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class P(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.src = src
        self.stack = []  # [tag, attrs, start_off, node]
        self.nodes = []
        self.lines = [0]
        for m in re.finditer('\n', src):
            self.lines.append(m.end())
    def off(self):
        l, c = self.getpos()
        return self.lines[l-1] + c
    def handle_starttag(self, tag, attrs):
        o = self.off()
        raw = self.get_starttag_text()
        node = {'tag': tag, 'attrs': dict(attrs), 'start': o, 'stag_end': o+len(raw), 'end': None, 'children': [], 'text': [], 'parent': self.stack[-1] if self.stack else None}
        if self.stack:
            self.stack[-1]['children'].append(node)
        self.nodes.append(node)
        if tag not in VOID:
            self.stack.append(node)
        else:
            node['end'] = o+len(raw)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1]['tag'] == tag and self.stack[-1]['end'] is None and tag not in VOID:
            n = self.stack.pop(); n['end'] = n['stag_end']
    def handle_endtag(self, tag):
        o = self.off()
        # pop to matching
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i]['tag'] == tag:
                end = self.src.find('>', o) + 1
                for n in self.stack[i:]:
                    n['end'] = end
                del self.stack[i:]
                return
    def handle_data(self, d):
        for n in self.stack:
            n['text'].append(d)

def texte(n):
    return re.sub(r'\s+', ' ', ''.join(n['text'])).strip()

def classes(n):
    return (n['attrs'].get('class') or '').split()

DOSSIER_MARQ = {'Synthèse', 'Fiche'}

def barres(path):
    with open(path, encoding='utf-8', newline='') as f:
        src = f.read()
    return barres_src(src)

def barres_src(src):
    p = P(src)
    try:
        p.feed(src); p.close()
    except Exception as e:
        return src, [], str(e)
    out = []
    for n in p.nodes:
        if n['tag'] not in ('div', 'nav'):
            continue
        cl = classes(n)
        if not ({'filtres', 'tabs'} & set(cl)) and n['attrs'].get('role') != 'tablist':
            continue
        items = [c for c in n['children'] if c['tag'] in ('button', 'a', 'span')]
        labs = [texte(c) for c in items]
        if not DOSSIER_MARQ <= set(labs):
            continue
        if 'Échanges' not in labs and 'Contrôles' not in labs:
            continue
        # dans une bande annotation ?
        anc = n['parent']; dans_note = False; dans_dialog = False
        while anc is not None:
            if anc['tag'] == 'aside' and 'annotation' in classes(anc):
                dans_note = True
            if anc['attrs'].get('role') == 'dialog':
                dans_dialog = True
            anc = anc['parent']
        on = []
        for i, c in enumerate(items):
            cc = classes(c)
            if any(k.endswith('--actif') or k in ('on', 'actif', 'is-on') for k in cc) or c['attrs'].get('aria-selected') == 'true' or c['attrs'].get('aria-current') in ('page', 'true'):
                on.append(i)
        out.append({
            'tag': n['tag'], 'cls': n['attrs'].get('class'), 'attrs': n['attrs'],
            'start': n['start'], 'end': n['end'], 'stag_end': n['stag_end'],
            'labs': labs, 'on': on, 'note': dans_note, 'dialog': dans_dialog,
            'items': [{'tag': c['tag'], 'attrs': c['attrs'], 'start': c['start'], 'end': c['end'], 'lab': texte(c)} for c in items],
            'n_children': len(n['children']),
        })
    return src, out, None

def pages():
    for d in sorted(os.listdir(EC)):
        if not d.startswith('images-module-'):
            continue
        for f in sorted(os.listdir(os.path.join(EC, d))):
            if f.endswith('.html') and f != 'index.html':
                yield d, f

if __name__ == '__main__':
    res = []
    errs = []
    for d, f in pages():
        src, bs, err = barres(os.path.join(EC, d, f))
        if err:
            errs.append((d, f, err))
        if bs:
            res.append({'f': f'{d}/{f}', 'bars': [{k: v for k, v in b.items() if k not in ('items',)} | {'itags': [(i['tag'], i['attrs'].get('class')) for i in b['items']]} for b in bs]})
    json.dump(res, open(sys.argv[1], 'w'), ensure_ascii=False)
    print(len(res), 'pages avec barre', len(errs), 'erreurs')
    for e in errs[:10]: print(e)

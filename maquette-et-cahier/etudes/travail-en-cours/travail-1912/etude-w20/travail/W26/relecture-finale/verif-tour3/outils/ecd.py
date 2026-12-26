"""Pages de l'expert-comptable déclaré (compte de l'en-tête « … · Expert-comptable déclaré ») : phrases adressées au
propriétaire dans le corps (hors bande), comparées à HEAD ; détail pour les pages changées par le lot."""
import os, re, html, subprocess, collections
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/'
EC = M + 'maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*class="annotation".*?</aside>', re.S)
AC = set(l.strip() for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/a-commiter.txt'))
MOTS = ['votre expert-comptable', 'votre comptable', 'Faites vérifier', 'votre cabinet', 'Votre crédit de TVA',
        'Vous voyez le même écran', 'préparée par le cabinet', 'par le cabinet', 'cabinet lié', 'Votre comptable',
        'après votre accord', 'votre TVA', 'Votre cabinet', 'À vérifier par votre', 'Saisi par J. Masson (propriétaire) · Modifier']
def texte(h):
    h = BANDE.sub('', h)
    h = re.sub(r'<(style|script)\b.*?</\1>', ' ', h, flags=re.S)
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)))
pages = []; tot = collections.Counter(); plus = []; detail = []
for base, ds, fs in os.walk(EC):
    for f in fs:
        if not f.endswith('.html') or f.startswith('depart-'):
            continue
        p = os.path.join(base, f)
        h = open(p, encoding='utf8', errors='replace').read()
        if 'Expert-comptable déclaré' not in h:
            continue
        m = re.search(r'<button aria-label="Menu du compte"[^>]*>.*?</button>', h, re.S)
        if not m or 'Expert-comptable déclaré' not in m.group(0):
            continue
        rel = os.path.relpath(p, M)
        t = texte(h)
        c = {w: t.count(w) for w in MOTS if t.count(w)}
        r = subprocess.run(['git', '-C', M, 'show', 'HEAD:' + rel], capture_output=True)
        ch = {}
        if r.returncode == 0:
            th = texte(r.stdout.decode('utf8', 'replace'))
            ch = {w: th.count(w) for w in MOTS if th.count(w)}
        pages.append(rel)
        for w, k in c.items(): tot[w] += k
        if any(c.get(w, 0) > ch.get(w, 0) for w in c):
            plus.append((rel, ch, c))
        if rel in AC and c:
            detail.append((rel, c))
print('pages de l’expert-comptable déclaré :', len(pages), '; dans a-commiter :', sum(1 for p in pages if p in AC))
print('mots relevés (toutes pages) :', dict(tot))
print('pages où le lot ajoute un mot :', len(plus))
for x in plus: print('  ', x)
print('pages du lot avec un mot relevé :', len(detail))
for x in detail: print('  ', x)

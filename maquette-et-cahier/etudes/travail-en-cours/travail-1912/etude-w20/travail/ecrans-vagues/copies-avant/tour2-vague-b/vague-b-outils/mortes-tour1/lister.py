"""Liste les lignes de bande des entrées de la vague B qui citent une ligne vide ou au-delà de la fin d'un fichier de règles
au commit 348f0bf0 (même lecture que verif-vague-b-1/outils/mortes.py), dédoublonnées par (citation, texte de la ligne).
Lecture seule. Lancer : python3 -I mortes-tour1/lister.py"""
import json, glob, re, html, subprocess, unicodedata, collections
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
L = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
CIT = re.compile(r'([\w-]+\.md),? ((?:l\. \d+(?:,| et)? ?)+)')
def n(s):
    s = unicodedata.normalize('NFC', s).replace('\u2019', "'").replace('\u00a0', ' ').replace('\u202f', ' ')
    return re.sub(r'\s+', ' ', s).strip()
def tx(x): return n(html.unescape(re.sub(r'<[^>]+>', ' ', x)))
cache = {}
def regle(f):
    if f not in cache:
        r = subprocess.run(['git', '-C', '/home/user/piliqiediteur', 'show', '348f0bf0:.claude/rules/' + f], capture_output=True, text=True)
        cache[f] = r.stdout.split('\n') if r.returncode == 0 else []
    return cache[f]
par = collections.OrderedDict()
for f in sorted(glob.glob(L + 'WB?.json')):
    d = json.load(open(f))
    for e in d['pages_a_corriger']:
        s = open(EC + e['chemin'], encoding='utf-8').read()
        m = BANDE.search(s)
        if not m: continue
        disp = [n(x['texte']) for x in e.get('bande_doit_disparaitre', [])]
        lis = [tx(x) for x in re.findall(r'<li\b[^>]*>(.*?)</li>', m.group(0), re.S)] or [tx(m.group(0))]
        for li in lis:
            for fic, suite in CIT.findall(li):
                if fic in ('questions.md', 'consignes-ecrans.md', 'donnees-fixes-des-images.md'): continue
                lg = regle(fic)
                if not lg: continue
                for k in map(int, re.findall(r'\d+', suite)):
                    if k > len(lg) or not lg[k - 1].strip():
                        c = '%s l. %d' % (fic, k)
                        if c == 'developpement.md l. 35' or any(dd and dd in li for dd in disp):
                            continue
                        par.setdefault((c, li), []).append(e['id'])
for (c, li), ids in par.items():
    print('##', c, '|', len(ids), 'entrées :', ' '.join(ids))
    print('   ', li[:600])
print(len(par), 'lignes distinctes ;', sum(len(v) for v in par.values()), 'citations')

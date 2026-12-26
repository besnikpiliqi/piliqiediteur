"""Pour les 25 pages d'avant le lot (B6) : HEAD contre l'actuel, hors bande ; la seule différence doit être le retrait de inert.
Et la bande : nouvelle ligne qui dit le retrait. Captures : 4, plus récentes que la page."""
import os, re, subprocess, html
M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/'
EC = M + 'maquette-et-cahier/en-cours/'
BANDE = re.compile(r'<aside\b[^>]*class="annotation".*?</aside>', re.S)
P = [l.strip() for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif-tour3/b6-pages.txt') if l.strip()]
AC = set(l.strip() for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/a-commiter.txt'))
for p in P:
    cur = open(EC + p, encoding='utf8').read()
    r = subprocess.run(['git', '-C', M, 'show', 'HEAD:maquette-et-cahier/en-cours/' + p], capture_output=True, text=True)
    head = r.stdout if r.returncode == 0 else None
    out = []
    if head is None:
        out.append('nouvelle (pas dans HEAD)')
    else:
        hb, cb = BANDE.sub('', head), BANDE.sub('', cur)
        hb2 = re.sub(r'(<(?:header class="top"|div class="shell"|div class="pile-m__page"))\s+inert(?:="")?>', r'\1>', hb)
        out.append('corps = HEAD sans inert' if hb2 == cb else 'CORPS DIFFÉRENT (%d/%d)' % (len(hb2), len(cb)))
        out.append('inert dans HEAD: %d' % len(re.findall(r'\binert\b', re.sub(r'<style\b.*?</style>|<script\b.*?</script>', '', hb, flags=re.S))))
        bh = BANDE.findall(head); bc = BANDE.findall(cur)
        lh = set(re.split(r'</li>|</p>', bh[0])) if bh else set()
        nouv = [html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x))).strip() for x in (re.split(r'</li>|</p>', bc[0]) if bc else []) if x not in lh]
        nouv = [x for x in nouv if x]
        out.append('lignes de bande nouvelles: %d %s' % (len(nouv), [x[:160] for x in nouv]))
    cb_ = re.sub(r'<style\b.*?</style>|<script\b.*?</script>', '', BANDE.sub('', cur), flags=re.S)
    out.append('inert restant: %d' % len(re.findall(r'\binert\b', cb_)))
    mt = os.path.getmtime(EC + p); base = p[:-5]
    caps = [base + s for s in ('-clair-1280.webp', '-clair-390.webp', '-sombre-1280.webp', '-sombre-390.webp')]
    ok = [c for c in caps if os.path.exists(EC + c) and os.path.getmtime(EC + c) > mt]
    inl = [c for c in caps if 'maquette-et-cahier/en-cours/' + c in AC]
    out.append('captures plus récentes %d/4, dans a-commiter %d/4, page dans a-commiter %s' % (len(ok), len(inl), ('maquette-et-cahier/en-cours/' + p) in AC))
    print(p); [print('   ', o) for o in out]

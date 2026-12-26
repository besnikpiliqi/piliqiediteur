import re, html as H, os
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def ecran(rel):
    t = open(EC + rel, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<aside\b[^>]*\bclass="[^"]*annotation[^"]*"[^>]*>.*?</aside>', ' ', t, flags=re.S)
    t = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = H.unescape(t).replace('\u202f', ' ').replace('\u00a0', ' ').replace('·', ' ')
    return re.sub(r'\s+', ' ', t).strip()

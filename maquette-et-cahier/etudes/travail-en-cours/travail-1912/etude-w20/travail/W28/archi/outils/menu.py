# Entrées du menu principal (nav#side) d'une page : groupes (« ng ») et entrées (« nl »), dans l'ordre.
import html, re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def menu(chemin):
    s = open(chemin if chemin.startswith('/') else EC + chemin, encoding='utf-8', errors='replace').read()
    m = re.search(r'<nav\b[^>]*\bid="side"[^>]*>(.*?)</nav>', s, re.S)
    if not m:
        return None
    t = m.group(1)
    out = []
    for g in re.finditer(r'<div class="ng"[^>]*>(.*?)</div>|<span class="nl"[^>]*>(.*?)</span>', t, re.S):
        if g.group(1) is not None:
            out.append('#' + html.unescape(re.sub(r'<[^>]+>', '', g.group(1))).strip())
        else:
            out.append(html.unescape(re.sub(r'<[^>]+>', '', g.group(2))).strip())
    return out
if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p, '::', ' | '.join(menu(p) or ['(pas de menu)']))

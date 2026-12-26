import re, html, sys
RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/'
def corps(chemin):
    s = open(RACINE + chemin, encoding='utf-8', errors='replace').read()
    s = re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>|<!--.*?-->', ' ', s, flags=re.S)
    annot = ''
    m = re.search(r'<aside[^>]*class="annotation"[^>]*>(.*?)</aside>', s, re.S)
    if m:
        annot = m.group(1); s = s.replace(m.group(0), ' ')
    s = re.sub(r'<header class="top">.*?</header>', ' ', s, flags=re.S)
    s = re.sub(r'<nav[^>]*class="side"[^>]*>.*?</nav>', ' ', s, flags=re.S)
    def t(x):
        x = re.sub(r'<(br|/p|/li|/tr|/h\d|/div|/button|/td|/th)[^>]*>', '\n', x)
        x = re.sub(r'<[^>]+>', ' ', x)
        x = html.unescape(x)
        x = re.sub(r'[ \t]+', ' ', x)
        return re.sub(r'\n\s*\n+', '\n', x).strip()
    return t(s), t(annot)
if __name__ == '__main__':
    n = int(sys.argv[1])
    for c in sys.argv[2:]:
        b, a = corps(c)
        print('#####', c)
        if n >= 0:
            print('--- ANNOTATION ---'); print(a[:n])
        print('--- CORPS ---'); print(b[:abs(n) if n else 100000])

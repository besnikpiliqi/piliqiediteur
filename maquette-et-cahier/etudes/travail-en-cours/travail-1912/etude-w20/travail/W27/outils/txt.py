import re, html, sys
def texte(chemin):
    d = open(chemin, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<svg.*?</svg>', ' ', d, flags=re.S)
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t
if __name__ == '__main__':
    for c in sys.argv[1:]:
        print('#####', c)
        print(texte(c))

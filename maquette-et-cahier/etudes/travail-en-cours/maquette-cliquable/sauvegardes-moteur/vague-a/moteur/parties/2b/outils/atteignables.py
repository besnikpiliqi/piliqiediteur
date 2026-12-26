"""Pages atteignables depuis « Commencer » par les liens des pages construites de parties/2b/sortie/."""
import glob, json, os, re, sys
R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/2b'
dec = json.load(open(R + '/decisions.json'))
start = sys.argv[1] if len(sys.argv) > 1 else dec['commencer']
pages = [os.path.basename(f)[:-5] for f in glob.glob(R + '/sortie/*.html') if not f.endswith('index.html')]
g = {}
for p in pages:
    s = open(R + '/sortie/%s.html' % p, encoding='utf8').read()
    g[p] = set(m for m in re.findall(r'<a [^>]*?href="([^"#]+)\.html"', s) if m in pages and m != p)
seen = {start}; q = [start]
while q:
    x = q.pop()
    for y in g[x]:
        if y not in seen:
            seen.add(y); q.append(y)
print('atteignables', len(seen), '/', len(pages))
if '-v' in sys.argv:
    for p in sorted(set(pages) - seen):
        print('  non atteignable :', p)

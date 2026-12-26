exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/noyau.py').read())
import collections
print(len(res))
for f in sorted(res):
    print(f.replace('en-cours/','').replace('images-module-','m').replace('.html',''), len(res[f]))

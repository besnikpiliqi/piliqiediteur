# Compare les jetons (accents graves, guillemets, citations fichier.md:N, codes d'écran et de geste, lots)
# entre deux ensembles de fichiers de la partie : jetons disparus et nouveaux.
import re, sys, glob, os
def jetons(fichiers):
    t = ''
    for f in fichiers:
        t += open(f, encoding='utf-8').read() + '\n'
    j = set()
    j |= {('code', x) for x in re.findall(r'`([^`\n]+)`', t)}
    j |= {('guill', x.strip()) for x in re.findall(r'«\s*([^«»\n]{1,200}?)\s*»', t)}
    j |= {('cit', x) for x in re.findall(r'([a-z0-9-]+\.md:\d+)', t)}
    j |= {('cit-court', x) for x in re.findall(r'(?<![\w.])(:\d{1,3})(?![\d])', t)}
    j |= {('ecran', x) for x in re.findall(r'\b([A-Z]{1,2}\d{1,2}[a-z]?\.\d{1,2}[a-z]?)\b', t)}
    j |= {('geste', x) for x in re.findall(r'\b([A-Z]\d{1,2}[a-d]?)\b', t)}
    j |= {('lot', x) for x in re.findall(r'\b(L\d{2,3})\b', t)}
    j |= {('nom', x) for x in re.findall(r'\b([a-z]+(?:_[a-z0-9]+){2,})\b', t)}
    return j
avant = sys.argv[1].split(',')
apres = sys.argv[2].split(',')
a, b = jetons(avant), jetons(apres)
manq = sorted(a - b)
nouv = sorted(b - a)
print(f'avant {len(a)} jetons, après {len(b)} ; disparus {len(manq)} ; nouveaux {len(nouv)}')
for k, x in manq:
    print('DISPARU', k, x)

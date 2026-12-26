# Clauses (morceaux séparés par « ; », « . » en fin de phrase, « | ») des fichiers d'avant absentes, mot pour mot,
# des fichiers d'après (espaces et ponctuation normalisés).
import re, sys
def clauses(fichiers):
    t = '\n'.join(open(f, encoding='utf-8').read() for f in fichiers)
    morceaux = re.split(r'\s;\s|\|\s|\.\s+(?=[A-ZÀ-Ý«`(])|\n', t)
    out = []
    for m in morceaux:
        n = re.sub(r'\s+', ' ', m).strip(' -*.:;,|')
        if len(n) >= 25:
            out.append(n)
    return out
avant = clauses(sys.argv[1].split(','))
apres_txt = re.sub(r'\s+', ' ', '\n'.join(open(f, encoding='utf-8').read() for f in sys.argv[2].split(',')))
manq = [c for c in dict.fromkeys(avant) if c not in apres_txt]
print(f'{len(set(avant))} clauses avant ; {len(manq)} absentes mot pour mot')
for c in manq:
    print('ABSENTE |', c[:400])

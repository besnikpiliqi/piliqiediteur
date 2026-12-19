"""Relève, page par page, les phrases de l'écran (au commit c88b3302) qui parlent d'un prix, d'une formule,
de jours comptés ou du contrat de l'abonnement. Usage : python3 -I extraire.py > ../o-extraits.txt"""
import os, re, sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/scripts')
import lire88 as L
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
TRIG = re.compile(r"49,00|58,80|53,17|54,00 €|par établissement|au jour près|[Jj]ours? comptés?|jours? sur \d|Prix fictif|sans limite|Un seul prix|tout compris|Légère|Étendue|Complète|[Ff]ormule|316,24|274,40|278,57|245,00|33,57|41,84|235,20|294,00|196,00|31,03|47,37|143,08|117,60|98,00|19,60|9,80 €|Espace du cabinet|à tout moment|sans frais|Sans terme|fin du jour|établissements? compté|résili|abonnement commence|rien n.est facturé|Rien n.est facturé|coûtera|compté dans votre abonnement")
def pages():
    for d in ['images-module-24', 'images-module-25', 'images-module-26', 'images-module-1c', 'images-module-1d', 'site-public', 'images-module-2b', 'images-module-2c', 'images-module-2d', 'images-module-13']:
        p = EC + d
        if not os.path.isdir(p):
            continue
        for f in sorted(os.listdir(p)):
            if f.endswith('.html') and not f.startswith('depart-') and f != 'index.html':
                yield d + '/' + f
out = {}
for rel in pages():
    t = L.ecran(rel)
    if t is None:
        continue
    # phrases : coupe aux fins de phrase et aux grands blocs
    morceaux = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-ÖÉÈ«])', t)
    hits = [m for m in morceaux if TRIG.search(m)]
    hits = [h if len(h) < 420 else h[:420] + '…' for h in hits]
    if hits:
        out[rel] = hits
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/extraits.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for rel, hs in out.items():
    print('##', rel, len(hs))

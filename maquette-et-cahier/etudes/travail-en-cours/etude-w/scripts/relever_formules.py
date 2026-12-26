"""Relevé de l'étude W : pages de en-cours/ (hors depart-* et essai-factures-recues/) qui parlent du prix ou de la formule de
l'abonnement aujourd'hui. Écran (hors bande) et bande séparés.
Sortie : etude-w/o-relevé-formules.txt et etude-w/releve-formules.json"""
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(__file__))
from lire import EC, ecran, bande, lire, ns

MOTIFS = {
    '49 €': re.compile(r"(?<![\d,.])(?<!\d )[−-]?49(?:,00)?\s*€"),
    'prix unique': re.compile(r"Un seul prix|un seul prix|tout compris|Tout compris|Tout est dans le prix|prix unique", re.I),
    'TTC 49': re.compile(r"58,80\s*€|53,17\s*€"),
    'exemple': re.compile(r"147,00\s*€|176,40\s*€|245,00\s*€|294,00\s*€"),
    'par établissement et par mois': re.compile(r"par établissement (?:compté |ouvert )?et par mois", re.I),
    'formule': re.compile(r"\bformules?\b", re.I),
    'nom de formule': re.compile(r"\b(?:Légère|Étendue|Complète)\b"),
    'limite de factures': re.compile(r"\d+ factures? sur \d+|au-delà de la limite|limite de factures", re.I),
    'Espace du cabinet': re.compile(r"Espace du cabinet"),
}
INDICES = re.compile(r"abonnement|par établissement|jours? sur \d|PILIQI|Espace du cabinet|établissements? (?:ouverts?|comptés?)|par mois|"
                     r"compté|formule|× 49|K7Q2XD9M4PTH8WRC|H3M8WQ5R2NXV7D4P", re.I)
FAUX = re.compile(r"CB EMBALLAGES|EMBALLAGES EXPRESS")
out = []
for d, sous, fs in os.walk(EC):
    sous[:] = sorted(x for x in sous if not x.startswith('depart-') and x != 'essai-factures-recues')
    for f in sorted(fs):
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        rel = os.path.relpath(os.path.join(d, f), EC)
        t = lire(rel)
        e = ecran(t)
        b = ' '.join(bande(t))
        hit = {}
        for k, m in MOTIFS.items():
            for partie, nom in ((e, 'ecran'), (b, 'bande')):
                for x in m.finditer(partie):
                    ctx = partie[max(0, x.start() - 140): x.end() + 80]
                    if k in ('49 €', 'TTC 49', 'exemple', 'formule', 'nom de formule') and not INDICES.search(ctx):
                        continue
                    if FAUX.search(ctx):
                        continue
                    if k == 'nom de formule' and not re.search(r'formule|abonnement|HT|Légère|Étendue', ctx, re.I):
                        continue
                    hit.setdefault(nom, {}).setdefault(k, []).append(ns(ctx))
        if hit:
            out.append({'page': rel, 'ecran': {k: len(v) for k, v in hit.get('ecran', {}).items()},
                        'bande': {k: len(v) for k, v in hit.get('bande', {}).items()},
                        'extraits_ecran': {k: v[:3] for k, v in hit.get('ecran', {}).items()}})
json.dump(out, open('/tmp/claude-0/s/776445562285/scratchpad/etude-w/releve-formules.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open('/tmp/claude-0/s/776445562285/scratchpad/etude-w/o-releve-formules.txt', 'w', encoding='utf-8') as o:
    o.write('Relevé du 15/12/2026, arbre de travail : %d pages\n' % len(out))
    for x in out:
        o.write('%s | écran %s | bande %s\n' % (x['page'], x['ecran'], x['bande']))
print(len(out))

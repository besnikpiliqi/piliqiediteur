"""Relève toutes les pages de en-cours/ (hors depart-*) que les formules font changer, avec ce qui y change.
Une page change si son texte visible (hors annotation) porte un marqueur du prix unique ou de l'abonnement.
Usage : python3 -I relever_pages.py <dossier en-cours> <pages-49-brut.json> <sortie.json>"""
import html as htmlmod, json, os, re, sys
racine, strict_json, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
strict = {r['page'] for r in json.load(open(strict_json, encoding='utf-8'))['retenues']}
MARQUEURS = {
    "prix unique": re.compile(r"Un seul prix|tout compris|Tout est dans le prix|un seul prix", re.I),
    "prix TTC de 49 €": re.compile(r"58,80\s*€|53,17\s*€"),
    "exemple chiffré": re.compile(r"147,00\s*€|176,40\s*€|245,00\s*€|294,00\s*€"),
    "abonnement": re.compile(r"Votre abonnement|page « Abonnement »|Abonnement\b|abonnement", re.I),
    "factures de PILIQI": re.compile(r"Factures? de PILIQI|facture de PILIQI|avoir de PILIQI", re.I),
    "espace du cabinet": re.compile(r"Espace du cabinet"),
    "prix par établissement": re.compile(r"par établissement (?:compté|ouvert) et par mois|HT par établissement|prix de l.abonnement", re.I),
}
FAUX = re.compile(r"CB EMBALLAGES|EMBALLAGES EXPRESS")
def visible(brut):
    brut = re.sub(r'<aside[^>]*class="annotation[^"]*"[^>]*>.*?</aside>', ' ', brut, flags=re.S)
    brut = re.sub(r"<style.*?</style>|<script.*?</script>", " ", brut, flags=re.S)
    t = re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"<[^>]+>", " ", brut)))
    i = t.find("Annotation de maquette")
    return t if i < 0 else t[:i]
pages = []
for dossier, sous, fichiers in os.walk(racine):
    sous[:] = sorted(s for s in sous if not s.startswith('depart'))
    for f in sorted(fichiers):
        if not f.endswith('.html') or f.startswith('depart') or f == 'index.html':
            continue
        chemin = os.path.join(dossier, f)
        rel = os.path.relpath(chemin, racine)
        t = visible(open(chemin, encoding='utf-8', errors='replace').read())
        trouves = [k for k, m in MARQUEURS.items() if m.search(t)]
        # « abonnement » seul ne suffit que dans les parties de l'abonnement, de l'éditeur et du site public
        partie_abonnement = re.search(r"module-24|module-25|site-public", rel) is not None
        forts = [k for k in trouves if k in ("prix unique", "prix TTC de 49 €", "prix par établissement")] if not partie_abonnement else [k for k in trouves if k not in ("abonnement", "factures de PILIQI", "espace du cabinet")]
        if FAUX.search(t) and forts == ['prix TTC de 49 €']:
            forts = []
        if rel in strict or forts:
            pages.append({'page': rel, 'montre_49': rel in strict, 'marqueurs': trouves})
json.dump(pages, open(sortie, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
n49 = sum(p['montre_49'] for p in pages)
print('pages qui changent :', len(pages), '; montrent 49 € :', n49, '; changent sans montrer 49 € :', len(pages) - n49)
for p in pages:
    if not p['montre_49']:
        print('  ', p['page'], p['marqueurs'])

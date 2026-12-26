"""Relevé des pages de la maquette touchées par le lot W27 (lecture seule)."""
import os, re, json, html, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W27/archi/releve.json'
BANDE = re.compile(r'<aside\b[^>]*\bclass="annotation"[^>]*>.*?</aside>', re.S)
def texte(s):
    t = BANDE.sub('', s)
    t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
    t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<head.*?</head>', '', t, flags=re.S)
    t = re.sub(r'<(br|p|div|h[1-6]|li|tr|td|th|section|header|nav|button|label|dt|dd|a|span)[^>]*>', '\n', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t\u00a0\u202f]+', ' ', t)
    return t
LIGNES_MENU = re.compile(r'^\s*Les caisses\s*$', re.M)
SOC = {
 'Mobile Express': 'MOBILE EXPRESS|Mobile Express', 'Maison Ferrand': 'Maison Ferrand|MAISON FERRAND',
 'Atelier Morel': 'Atelier Morel|ATELIER MOREL', 'Hôtel des Tilleuls': 'Hôtel des Tilleuls|HÔTEL DES TILLEULS|Hotel des Tilleuls',
 'Logistique Rivage': 'Logistique Rivage|LOGISTIQUE RIVAGE', 'Brasserie du Quai': 'Brasserie du Quai|BRASSERIE DU QUAI',
 'Boulangerie des Quais': 'Boulangerie des Quais|BOULANGERIE DES QUAIS', 'Cabinet Exemple': 'Cabinet Exemple|CABINET EXEMPLE',
}
MOTIFS = {
 'menu_les_caisses': None,
 'bulle_caisse_personnelle': r"et une caisse personnelle",
 'autant_de_caisses': r"Autant de caisses",
 'prix_49': r"49,00\s*€", 'prix_54': r"54,00\s*€", 'prix_fictif': r"Prix fictif",
 'me_245': r"245,00\s*€", 'me_287': r"287,70", 'me_308': r"308,12", 'me_294': r"294,00", 'me_270': r"270,00", 'me_235_20': r"235,20", 'me_196': r"196,00", 'me_261': r"261,20",
 'me_2499': r"2\s?499,00", 'me_2934': r"2\s?934,54", 'me_235_00': r"235,00\s*€", 'me_275': r"275,70", 'me_250': r"250,00\s*€",
 'am_100_80': r"100,80", 'am_43_68': r"43,68", 'am_245_28': r"245,28", 'am_36_40': r"36,40", 'am_84': r"84,00\s*€",
 'bq_65': r"65,00\s*€", 'bq_99': r"99,00\s*€", 'bq_54_51': r"54,51", 'bq_83_03': r"83,03", 'bq_118_80': r"118,80", 'bq_99_64': r"99,64", 'bq_65_41': r"65,41",
 'mf_199_70': r"199,70",
 'tk_cav': r"TK-CAV-",
 'ouvrir_la_caisse': r"Ouvrir la caisse", 'fermer_la_caisse': r"Fermer la caisse",
}
res = {}
for dp, dn, fn in os.walk(EC):
    rel = dp[len(EC):]
    if rel.startswith(('essai-factures-recues', 'images-remises-p1-p2')):
        continue
    for f in fn:
        if not f.endswith('.html') or f.startswith('depart-') or f == 'index.html':
            continue
        chemin = (rel + '/' if rel else '') + f
        s = open(os.path.join(dp, f), encoding='utf-8', errors='replace').read()
        t = texte(s)
        socs = [k for k, v in SOC.items() if re.search(v, t)]
        hits = {}
        for k, m in MOTIFS.items():
            if k == 'menu_les_caisses':
                n = len(LIGNES_MENU.findall(t))
            else:
                n = len(re.findall(m, t))
            if n:
                hits[k] = n
        if hits:
            res[chemin] = {'societes': socs, 'hits': hits}
json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(res), 'pages')

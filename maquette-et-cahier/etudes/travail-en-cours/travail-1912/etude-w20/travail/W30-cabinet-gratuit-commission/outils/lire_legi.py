# Lit les articles d'un extrait de la base LEGI (DILA) : texte, etat, dates de version.
import sys, os, re, html
import xml.etree.ElementTree as ET
racine = sys.argv[1]
voulu = {
    'LEGITEXT000006069163': ['1','2','7 ter','21','22','23','24'],
    'JORFTEXT000025596222': ['141','144','145','146','147','150','151','152','155','156','157','158','161','162','163'],
    'LEGITEXT000006069565': ['L121-1','L121-2','L121-3','L121-4','L121-5'],
    'LEGITEXT000006070719': ['445-1','445-2'],
    'LEGITEXT000005634379': ['L441-1','L441-9','L442-1'],
}
res = {}
for d, _, fs in os.walk(racine):
    cle = next((k for k in voulu if k in d), None)
    if not cle or '/article/' not in d:
        continue
    for f in fs:
        if not f.endswith('.xml'):
            continue
        x = ET.parse(os.path.join(d, f)).getroot()
        num = (x.findtext('.//META_ARTICLE/NUM') or '').strip()
        if num not in voulu[cle]:
            continue
        deb = x.findtext('.//META_ARTICLE/DATE_DEBUT') or ''
        fin = x.findtext('.//META_ARTICLE/DATE_FIN') or ''
        etat = x.findtext('.//META_ARTICLE/ETAT') or ''
        ident = x.findtext('.//META_COMMUN/ID') or ''
        bt = x.find('.//BLOC_TEXTUEL/CONTENU')
        texte = ''
        if bt is not None:
            brut = ET.tostring(bt, encoding='unicode')
            brut = re.sub(r'<br\s*/?>|</p>', '\n', brut)
            texte = html.unescape(re.sub(r'<[^>]+>', '', brut))
            texte = re.sub(r'[ \t\xa0]+', ' ', texte)
            texte = re.sub(r'\n\s*\n+', '\n', texte).strip()
        res.setdefault((cle, num), []).append((deb, fin, etat, ident, texte))
for cle in voulu:
    for num in voulu[cle]:
        v = sorted(res.get((cle, num), []))
        print('=' * 90)
        print(cle, 'art.', num, 'versions:', ' | '.join(f'{a}>{b} {c} {i}' for a, b, c, i, _ in v))
        for a, b, c, i, t in v:
            if a <= '2026-12-24' < b:
                print(f'--- en vigueur au 24/12/2026 : {i} depuis {a} ({c})')
                print(t)

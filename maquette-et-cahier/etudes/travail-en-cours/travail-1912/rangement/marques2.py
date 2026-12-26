# Marques de provenance : ne garde que « décision de Claude » (et « option recommandée »), sans date, séance ni numéro de question.
# Une décision de l'éditeur ne porte pas de marque, sauf la partie d'une phrase qu'une décision de Claude entoure.
# Usage : python3 -I marques2.py essai|ecrire|liste fichier...
import re, sys, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
FORCES = json.load(open(os.path.join(ICI, 'forces.json'), encoding='utf-8')) if os.path.exists(os.path.join(ICI, 'forces.json')) else {}
D = r'(?:et )?(?:du |le )?\d{1,2}/\d{1,2}/2026'
REF = r'(?:S\d+[a-z]?(?:-[A-Za-z0-9.]+)*|Q[A-Z]{0,2}\d+(?:[.-]\d+)*(?: bis| ter)?|L\d+|idée \d+)'
MARQUE = re.compile(r"décisions? de Claude|décisions? de l'éditeur|décisions? du \d|remarques? de l'éditeur|choix laissé à Claude")
OPEN_Q = {'Q18.2', 'Q17.7', 'QW15-19'}
def segment(s):
    """Renvoie (auteur, reco, texte gardé) ou None si le segment n'est pas une marque."""
    if not MARQUE.search(s):
        return None
    label = ''
    m = re.match(r'^(.*?) : (décision.*|remarque.*)$', s)
    corps = s
    if m:
        label, corps = m.group(1), m.group(2)
    claude = 'de Claude' in corps
    reco = 'option recommandée' in corps or 'options recommandées' in corps
    reste = corps
    for p in [r"décisions? de Claude", r"décisions? de l'éditeur", r"remarques? de l'éditeur", r"décisions?",
              r"options? recommandées?", r"question posée à l'éditeur", r"choix laissé à Claude par l'éditeur",
              r"à la demande de l'éditeur(?: " + D + ")?", r"remarque sur " + REF, D, r"\b" + REF + r"\b"]:
        reste = re.sub(p, '', reste)
    reste = re.sub(r'^[\s,;:]+|[\s,;:]+$', '', reste)
    reste = re.sub(r'(\s*,\s*)+', ', ', reste)
    reste = re.sub(r'  +', ' ', reste)
    lab = label.strip()
    if re.fullmatch(r'(?:' + REF + r'(?:, )?)+', lab or 'x'):
        lab = ''
    opens = [q for q in OPEN_Q if q in s]
    return ('C' if claude else 'E', reco, lab, reste, opens)
def normalise(contenu):
    if contenu in FORCES:
        return FORCES[contenu]
    segs = contenu.split(' ; ')
    parsed = [segment(s) for s in segs]
    if all(p is None for p in parsed):
        return contenu
    a_claude = any(p and p[0] == 'C' for p in parsed)
    out = []
    for s, p in zip(segs, parsed):
        if p is None:
            out.append(s); continue
        auteur, reco, lab, reste, opens = p
        if auteur == 'C':
            t = 'décision de Claude' + (', option recommandée' if reco else '') + (', ' + reste if reste else '')
            if opens: t += ', ' + ', '.join(opens) + ' ouverte'
            out.append((lab + ' : ' + t) if lab else t)
        else:
            if a_claude and lab:
                out.append(lab + " : décision de l'éditeur" + (', ' + reste if reste else ''))
            elif reste:
                out.append(((lab + ' : ') if lab else '') + reste)
            elif lab and len(lab.split()) > 4:
                out.append(lab)
            # sinon : marque de l'éditeur effacée
    # segments de Claude sans étiquette : un seul
    nus = [o for o in out if o.startswith('décision de Claude') and o in ('décision de Claude', 'décision de Claude, option recommandée')]
    if len(nus) > 1:
        garde = 'décision de Claude, option recommandée' if 'décision de Claude, option recommandée' in nus else 'décision de Claude'
        out2 = []; mis = False
        for o in out:
            if o in nus:
                if not mis: out2.append(garde); mis = True
            else: out2.append(o)
        out = out2
    if not out:
        return None
    return ' ; '.join(out)
PAREN = re.compile(r' ?\(([^()]*)\)')
def nettoie(t):
    def rep(m):
        c = m.group(1)
        if not MARQUE.search(c):
            return m.group(0)
        n = normalise(c)
        if n is None:
            return ''
        sp = ' ' if m.group(0).startswith(' ') else ''
        return sp + '(' + n + ')'
    t2 = PAREN.sub(rep, t)
    # marques de Claude répétées côte à côte
    t2 = re.sub(r'\(décision de Claude(, option recommandée)?\)( \(décision de Claude(?:, option recommandée)?\))+',
                lambda m: '(décision de Claude, option recommandée)' if 'recommandée' in m.group(0) else '(décision de Claude)', t2)
    return t2
if __name__ == '__main__':
    mode, fichiers = sys.argv[1], sys.argv[2:]
    vus = {}
    tot_av = tot_ap = 0
    for f in fichiers:
        t = open(f, encoding='utf-8').read()
        n = nettoie(t)
        assert t.count('\n') == n.count('\n'), f
        assert len(re.findall(r'^\s*- ', t, re.M)) == len(re.findall(r'^\s*- ', n, re.M)), f
        tot_av += len(t); tot_ap += len(n)
        for m in PAREN.finditer(t):
            c = m.group(1)
            if MARQUE.search(c):
                r = normalise(c)
                if r not in ('décision de Claude', 'décision de Claude, option recommandée', None) or ' ; ' in c or ' : ' in c:
                    vus.setdefault(c, (r, f.split('/')[-1]))
        if mode == 'ecrire' and n != t:
            open(f, 'w', encoding='utf-8').write(n)
        if mode != 'liste':
            print(f'{len(t):7d} -> {len(n):7d}  {f.split("/")[-1]}')
    print('total', tot_av, '->', tot_ap)
    if mode == 'liste':
        for c, (r, f) in sorted(vus.items()):
            print(json.dumps({'f': f, 'avant': c, 'apres': r}, ensure_ascii=False))

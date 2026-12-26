# Marques de provenance : ne garde que « décision de Claude » (et « option recommandée »), sans date, séance ni numéro de question.
# Une décision de l'éditeur ne porte pas de marque, sauf la partie d'une phrase qu'une décision de Claude entoure.
# Usage : python3 -I marques3.py essai|ecrire|liste fichier...
import re, sys, json, os
ICI = os.path.dirname(os.path.abspath(__file__))
FP = os.path.join(ICI, 'forces.json')
FORCES = json.load(open(FP, encoding='utf-8')) if os.path.exists(FP) else {}
GARDE_ETIQUETTE = set(json.load(open(os.path.join(ICI, 'etiquettes.json'), encoding='utf-8'))) if os.path.exists(os.path.join(ICI, 'etiquettes.json')) else set()
D = r'(?:et )?(?:du |le |des \d{1,2} au )?\d{1,2}/\d{1,2}/2026'
R1 = r'(?:S\d+[a-z]?(?:-[A-Za-z0-9.]+)*|Q[A-Z]{0,2}\d+(?:[.-]\d+)*(?: bis| ter)?|B-Q\d+|H\d+|L\d+|idées? \d+(?: et \d+)?(?: du site public)?)'
REF = R1 + r'(?: à ' + R1 + r')?'
MARQUE = re.compile(r"décisions? de Claude|décisions? de l'éditeur|décisions? du \d|remarques? de l'éditeur|choix laissé à Claude|question posée à l'éditeur")
OPEN_Q = ['Q18.2', 'Q17.7', 'QW15-19']
def segment(s):
    if not MARQUE.search(s):
        return None
    label = ''
    m = re.match(r'^(.*?) : (.*)$', s)
    corps = s
    if m and not MARQUE.search(m.group(1)) and MARQUE.search(m.group(2)):
        label, corps = m.group(1), m.group(2)
    claude = ('de Claude' in corps or 'question posée' in corps) and 'confirmée' not in corps
    reco = 'option recommandée' in corps or 'options recommandées' in corps or 'question posée' in corps
    pre = ''
    m2 = re.match(r'^(.*?),? (?=décision|remarque)', corps)
    if m2 and m2.group(1) and not MARQUE.search(m2.group(1)) and not re.fullmatch(r'(?:' + REF + r'(?:,? )?)+,?', m2.group(1)):
        pre, corps = m2.group(1), corps[m2.end():]
    reste = corps
    for p in [r",? qui remplace (?:celle )?(?:" + D + r" )?(?:sur )?" + REF, r"la consigne de l'éditeur (?:" + D + r" )?de suivre ",
              r",? après celles de l'éditeur(?: " + D + r")?", r",? confirmée(?: " + D + r")?",
              r"décisions? de Claude", r"décisions? de l'éditeur", r"remarques? de l'éditeur", r"décisions?",
              r"options? recommandées?", r"question posée à l'éditeur", r"choix laissé à Claude par l'éditeur",
              r"à la demande de l'éditeur(?: " + D + ")?", r"\bsur " + REF, D, r"(?:,? et )?\b" + REF + r"\b", r"\bremarque\b"]:
        reste = re.sub(p, '', reste)
    reste = re.sub(r'  +', ' ', reste)
    reste = re.sub(r'(\s*,\s*)+', ', ', reste)
    reste = re.sub(r'^[\s,;:]+|[\s,;:]+$', '', reste)
    lab = label.strip()
    lab = re.sub(r'^(?:' + REF + r'(?:,? )?)+', '', lab).strip(' ,')
    opens = [q for q in OPEN_Q if q in s]
    return ('C' if claude else 'E', reco, lab, pre, reste, opens)
def normalise(contenu):
    if contenu in FORCES:
        return FORCES[contenu]
    c2 = re.sub(r" et (?=décision)", ' ; ', contenu)
    segs = c2.split(' ; ')
    parsed = [segment(s) for s in segs]
    if all(p is None for p in parsed):
        return contenu
    a_claude = any(p and p[0] == 'C' for p in parsed)
    reco_nu = any(p and p[0] == 'C' and not p[2] and p[1] for p in parsed)
    claude_nu = any(p and p[0] == 'C' and not p[2] for p in parsed)
    edit_nu = any(p and p[0] == 'E' and not p[2] and not p[3] and not p[4] for p in parsed)
    out = []
    for s, p in zip(segs, parsed):
        if p is None:
            out.append(s); continue
        auteur, reco, lab, pre, reste, opens = p
        if auteur == 'C':
            if not lab:
                t = ("décision de l'éditeur, précisée par Claude" if edit_nu else 'décision de Claude') + (', option recommandée' if reco_nu else '')
                t += (', ' + reste if reste else '')
                if opens: t += ', ' + ', '.join(opens) + ' ouverte'
                out.append((pre + ', ' + t) if pre else t)
            else:
                if claude_nu and (reco == reco_nu) and not reste and not opens:
                    continue  # déjà dit par la marque de toute la phrase
                t = 'décision de Claude' + (', option recommandée' if reco else '') + (', ' + reste if reste else '')
                if opens: t += ', ' + ', '.join(opens) + ' ouverte'
                out.append(lab + ' : ' + ((pre + ', ') if pre else '') + t)
        else:
            if edit_nu and lab and a_claude:
                continue  # toute la phrase est déjà de l'éditeur
            if a_claude and lab:
                out.append(lab + " : " + ((pre + ', ') if pre else '') + "décision de l'éditeur" + (', ' + reste if reste else ''))
            else:
                bouts = [x for x in [pre, (lab if lab in GARDE_ETIQUETTE else ''), reste] if x]
                if bouts:
                    out.append(', '.join(bouts))
    # une seule marque de Claude sans étiquette
    vus = set(); out2 = []
    for o in out:
        if o in ('décision de Claude', 'décision de Claude, option recommandée', "décision de l'éditeur, précisée par Claude", "décision de l'éditeur, précisée par Claude, option recommandée"):
            if 'nu' in vus: continue
            vus.add('nu')
        out2.append(o)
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

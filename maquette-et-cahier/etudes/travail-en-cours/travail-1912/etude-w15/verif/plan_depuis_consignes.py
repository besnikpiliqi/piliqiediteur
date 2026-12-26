"""Plan des lots W15, tiré des consignes de dessin (etude-w15/consignes-w15.md) : écrit etude-w15/plan.json, que lit
verif/porte-lot-w15.py. Copie adaptée de etude-w14/verif/plan_depuis_consignes.py (20/12/2026) : chemins et lots W15, base
c34554af ; chaque carte et chaque titre d'une galerie gardent la place de leur propre ligne « Groupe » (« apres_cartes_de »,
« avant ») ; en plus, la phrase d'une carte nouvelle d'une galerie, donnée par « la carte `…`, titre « … », étiquette « … »,
phrase « … » » ou par une sous-ligne « nom · « titre » · phrase « … » », va dans le plan (champ « phrase » de la carte), et la
porte la compare au texte de la carte.

Usage :
  python3 -I plan_depuis_consignes.py                 lit les consignes, écrit etude-w15/plan.json et verif/o-plan.txt
  python3 -I plan_depuis_consignes.py --consignes F --sortie P --compte-rendu T
                                                       essai : lit F, écrit P et T

Ce que le script lit (20/12/2026) :
  - chaque section « ## Lot W15<x> » jusqu'à « ## Ton compte rendu » : un lot ajouté avant ce titre se lit de même ;
  - dans un lot, chaque sous-section « ### W15<x>-<n> · … » donne une page, une galerie ou des pages corrigées ; un lot sans
    sous-section se lit par ses lignes « - Page corrigée : `…` », « Sur chaque page : » et « En plus, sur `…` : » (forme gardée
    de W13, que les consignes W15 n'emploient pas) ;
  - pour chaque page : « Départ », « Page nouvelle », « Page corrigée », « Galerie », « Façon » (façon, `<title>`, page sans
    bande ; ou une façon par page, en sous-lignes), « Écran… » et ses sous-lignes, « Bande… » et « Bande de `…` » et leurs lignes
    numérotées ; pour une galerie, « Chapeau », « Sommaire… », « Groupe… » (titres, cartes et leur phrase), « Titre `<h3 id>` »
    et « Carte `…`, phrase » ;
  - dans l'introduction d'un lot, les façons propres au lot : « **part** … leur page d'origine, `…` ou `…`, ne change pas » et
    « **copie** … identique, octet pour octet, à sa source » ;
  - chaque texte entre « » (guillemets imbriqués compris) et chaque code entre ` d'une ligne d'écran reçoit un rôle par une règle
    nommée (champ « regle » du plan) : à l'écran ; parti de l'écran (entièrement, ou au moins une fois de moins quand la
    consigne vise un élément : rangée, ligne, fenêtre, bouton…) ; repère (« après », « avant », « sous », « entre », rubrique
    d'une ligne) ; aspect d'une autre page ; balisage présent ou parti ; lien ; ordre ;
  - les lignes de bande se prennent telles quelles, dans le `<li>…</li>` des consignes ; « la ligne des onglets de W15e » et
    « La ligne 2 de R13.3, telle quelle » (formes gardées de W13) se résolvent, sinon la bande est dite incomplète ;
  - le hachage SHA-256 des consignes va dans le plan : la porte refuse un plan tiré d'autres consignes.
Une phrase, ou un texte entre « », qu'aucune règle ne lit va dans « non_lus » de sa page (ou du lot), avec son numéro de ligne :
il n'est jamais deviné. Ce qu'une phrase lue dit en plus de ses textes (aspect, valeurs sans guillemets, état d'une case, style
d'un bouton, compte) va dans « non_verifies » : la porte ne sait pas le vérifier.
"""
import datetime
import hashlib
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'


def arg(nom, defaut=None):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defaut


CONSIGNES = arg('--consignes', R + 'etude-w15/consignes-w15.md')
SORTIE = arg('--sortie', R + 'etude-w15/plan.json')
COMPTE_RENDU = arg('--compte-rendu', R + 'etude-w15/verif/o-plan.txt')
FACONS = ('ajout-a-part', 'part-a-creer', 'nouveau', 'claude', 'galerie', 'part', 'copie')
NOUVELLES = ('ajout-a-part', 'part-a-creer', 'nouveau')


def ns(s):
    return re.sub(r'\s+', ' ', (s or '').replace('\u00a0', ' ').replace('\u202f', ' ')).strip()


def copie_json(x):
    return json.loads(json.dumps(x))


# ------------------------------------------------------------------ guillemets, code, propositions
def morceaux(s):
    """Découpe une ligne en ('t', texte), ('q', texte entre « », guillemets imbriqués gardés), ('c', code entre `)."""
    out, buf, i = [], [], 0
    while i < len(s):
        ch = s[i]
        if ch == '`':
            j = s.find('`', i + 1)
            if j < 0:
                raise ValueError('` sans fin')
            if buf:
                out.append(('t', ''.join(buf)))
                buf = []
            out.append(('c', s[i + 1:j]))
            i = j + 1
            continue
        if ch == '«':
            prof, j = 0, i
            while j < len(s):
                if s[j] == '«':
                    prof += 1
                elif s[j] == '»':
                    prof -= 1
                    if prof == 0:
                        break
                j += 1
            if prof != 0:
                raise ValueError('« sans fin')
            if buf:
                out.append(('t', ''.join(buf)))
                buf = []
            out.append(('q', s[i + 1:j].strip()))
            i = j + 1
            continue
        buf.append(ch)
        i += 1
    if buf:
        out.append(('t', ''.join(buf)))
    return out


def recoller(ms):
    return ''.join('« %s »' % x if k == 'q' else '`%s`' % x if k == 'c' else x for k, x in ms)


def propositions(ms):
    """Coupe les morceaux au « ; » et à la fin d'une phrase (« . » suivi d'une majuscule), hors parenthèses."""
    out, cour, prof = [], [], 0
    for n_m, (k, x) in enumerate(ms):
        if k != 't':
            cour.append((k, x))
            continue
        suivant = ms[n_m + 1] if n_m + 1 < len(ms) else None
        suivant_maj = bool(suivant and suivant[0] in ('q', 'c') and suivant[1][:1].isupper())
        buf, i = '', 0
        while i < len(x):
            ch = x[i]
            if ch == '(':
                prof += 1
            elif ch == ')':
                prof = max(0, prof - 1)
            fin_phrase = ch == '.' and (i + 1 == len(x) or (x[i + 1] == ' ' and i + 2 < len(x) and x[i + 2].isupper())
                                        or (x[i + 1] == ' ' and not x[i + 1:].strip() and suivant_maj))
            if prof == 0 and (ch == ';' or fin_phrase):
                cour.append(('t', buf + ('.' if ch == '.' else '')))
                out.append(cour)
                cour, buf = [], ''
                i += 1
                continue
            buf += ch
            i += 1
        if buf:
            cour.append(('t', buf))
    if cour:
        out.append(cour)
    return [c for c in out if any(k != 't' or x.strip(' .;,') for k, x in c)]


def gabarit(ms):
    """Texte d'une proposition, chaque texte entre « » remplacé par ⟪n⟫ et chaque code par ⟦n⟧."""
    out, nq, nc = [], 0, 0
    for k, x in ms:
        if k == 'q':
            out.append('⟪%d⟫' % nq)
            nq += 1
        elif k == 'c':
            out.append('⟦%d⟧' % nc)
            nc += 1
        else:
            out.append(x)
    return ''.join(out)


def sans_parentheses(s):
    while True:
        t = re.sub(r'\([^()]*\)', ' ', s)
        if t == s:
            return s
        s = t


# ------------------------------------------------------------------ règles de lecture d'une proposition d'écran
# « Retiré : … », « Retirés de A3 : … », « retiré : … » : tout ce qui suit part de l'écran
RETRAIT_DEBUT = re.compile(r'^\s*(?:Retirés?|Retirées?|retirés?|retirées?)\b[^⟪⟦]*?:')
# verbe « retire » (« retire la dernière entrée », « retire-le en entier ») : tout ce qui le suit part de l'écran
RETIRE = re.compile(r'\bretire(?:-le|-la|-les)?\b')
# « … est retirée », « … retirés », « … se retirent », « … ne se recopie pas » : ce qui précède part de l'écran
RETRAIT_FIN = re.compile(r'\b(?:est retirée?|sont retirée?s|retirée?s?|se retirent|se retire|ne se recopie pas|ne se recopient pas)\s*[.]?\s*$')
# « … reste », « … restent tels quels », « … ne changent pas » : ce qui précède reste à l'écran
RESTE_FIN = re.compile(r'\b(?:reste tel quel|restent tels quels|reste telle quelle|restent telles quelles|reste|restent|ne change pas|'
                       r'ne changent pas)\s*[.]?\s*$')
ASPECT = re.compile(r'dans l[’\']aspect d(?:e|u|es)\s+(?:la |le |l[’\']|les |d[’\']une? |des )?[\wéèêàç-]*\s*$')
REPERE = re.compile(r'(?:\b(?:après|avant|sous|entre|dans|[Aa]u-dessus d[eu])(?: le| la| les| l[’\']| du| des)?(?: tableau| section|'
                    r' groupe| bloc| carte| rangée| ligne)?|\bjuste avant|\bdans l[’\']|\b[Pp]artie|\bdu groupe)\s*$')
# élément nommé par son texte (« la rangée « … » », « la fenêtre « … » », « son bouton « … » ») : il en part une fois
ELEMENT = re.compile(r'\b(?:rangées?|lignes?|fenêtres?|boutons?|onglets?|éléments?|badges?|groupes?|entrées?|étapes?|blocs?|Bloc|bandeau|'
                     r'intitulés?)'
                     r'\b[^⟪⟫⟦⟧,;]{0,40}$')
# texte d'un élément nommé : « titre « … » », « bouton « … » », « l'aide « … » », « Client : « … » »…
FENTE = re.compile(
    r'(?:\b(?:titre|sous-titre|étiquette|champs?|aide|boutons?(?: radio)?|cases?|liens?|note|rangées?|ligne|texte|textes|groupe|'
    r'[Bb]loc(?: nouveau)?|[Cc]arte|tableau|colonnes|liste|fenêtre(?: ouverte)?|page|paragraphe|puis|tels quels|telles quelles)'
    r'|·|=|:)\s*[,]?\s*$')
LIAISON = re.compile(r'^\s*(?:\([^()]*\))?\s*(?:,|et|puis|ou|·|=)?\s*(?:,|et|puis)?\s*$')
APOS = '[’\']'


def lire_proposition(cl, num, ctx):
    """Rôle de chaque texte entre « » et de chaque code d'une proposition d'écran. Renvoie (vérifications, non lus)."""
    verifs, non_lus = [], []
    tb = gabarit(cl)
    quotes = [x for k, x in cl if k == 'q']
    codes = [x for k, x in cl if k == 'c']
    tb_np = sans_parentheses(tb)
    tete_fin = tb_np.rfind(':')
    queue = tb_np[tete_fin + 1:] if tete_fin >= 0 else tb_np
    dans_queue = set(int(n) for n in re.findall(r'⟪(\d+)⟫', queue))
    retrait_debut = bool(RETRAIT_DEBUT.search(tb))
    m_retire = RETIRE.search(tb)
    pos_retire = m_retire.start() if m_retire else None
    m_pronom = re.search(r'\bretire-(?:le|la|les)\b', tb)
    retrait_fin = bool(RETRAIT_FIN.search(tb_np))
    reste_fin = bool(RESTE_FIN.search(tb_np))
    rien_d_autre = bool(re.match(r'^\s*Rien d%sautre ne change\s*:' % APOS, tb))
    c_est_celle = bool(re.match(r'^\s*C%sest (?:celle|celui)\b' % APOS, tb)) and ctx.get('prec_retrait')
    deux_fois = '(deux fois' in tb
    n_fois = 2 if deux_fois else 1
    devient = tb.find(' devient ')
    herite = ctx.get('retrait')
    # paires de code « `a` → `b` » (balisage)
    paires_code = {}
    for m in re.finditer(r'⟦(\d+)⟧\s*(?:\([^()]*\)\s*)?→\s*⟦(\d+)⟧', tb):
        paires_code[int(m.group(1))] = 'a'
        paires_code[int(m.group(2))] = 'b'
    role_prec = None
    for i, q in enumerate(quotes):
        jeton = '⟪%d⟫' % i
        pos = tb.find(jeton)
        avant, apres = tb[:pos], tb[pos + len(jeton):]
        avant_np = sans_parentheses(avant)
        prec = avant.rfind('⟫')
        entre = avant[prec + 1:] if prec >= 0 else None
        role, regle, mode = None, None, None
        element = bool(ELEMENT.search(avant))
        suite_de_parti = entre is not None and role_prec == 'parti' and bool(LIAISON.match(entre))
        mode_prec = next((v.get('mode') for v in reversed(verifs) if v['quoi'] == 'parti'), 'tous')
        if re.match(r'^\s*→', apres):
            role, regle = 'parti', 'côté « a » de « a » → « b »'
            mode = 'un' if (element or deux_fois) else 'tous'
        elif re.search(r'→\s*$', avant):
            role, regle = 'present', 'côté « b » de « a » → « b »'
        elif re.search(r'à la place de\s*$', avant):
            role, regle, mode = 'parti', '« b » choisi à la place de « a »', 'un'
        elif re.match(r'^\s*choisie? à la place de', apres):
            role, regle = 'present', '« b » choisi à la place de « a »'
        elif re.search(r'n%s(?:a|ont) pas de\s*$' % APOS, avant):
            role, regle, mode = 'parti', 'constat « n’a pas de « … » »', 'zero'
        elif herite or c_est_celle:
            role, regle, mode = 'parti', ('sous-ligne d’un élément retiré' if herite else '« C’est celle … » : l’élément retiré'), 'un'
        elif pos_retire is not None and pos > pos_retire:
            role, regle = 'parti', 'après le verbe « retire »'
            mode = 'un' if element else (mode_prec if suite_de_parti else 'tous')
        elif m_pronom and pos < m_pronom.start() and element:
            role, regle, mode = 'parti', 'élément nommé, puis « retire-le »', 'un'
        elif devient >= 0 and (tete_fin < 0 or i in dans_queue):
            if pos < devient:
                role, regle = 'parti', '« a » devient « b »'
                mode = 'un' if element else 'tous'
            else:
                role, regle = 'present', '« a » devient « b »'
        elif retrait_fin and i in dans_queue:
            role, regle = 'parti', 'proposition qui finit par « est retirée », « retirés », « se retirent », « ne se recopie pas »'
            mode = 'un' if element else (mode_prec if suite_de_parti else 'tous')
        elif retrait_debut:
            role, regle = 'parti', 'proposition « Retiré : … »'
            mode = 'un' if element else (mode_prec if suite_de_parti else 'tous')
        elif re.match(r'^\s*en lien\b', apres):
            role, regle = 'present', '« X » en lien'
        elif (reste_fin and i in dans_queue) or re.match(r'^\s*(?:reste|restent)\b', apres) or (rien_d_autre and i in dans_queue):
            role, regle = 'present', 'proposition « … reste », « … restent », « … ne changent pas », « Rien d’autre ne change : … »'
        elif ASPECT.search(avant_np):
            role, regle = 'aspect', '« dans l’aspect de … « X » » : aspect d’une autre page'
        elif REPERE.search(avant_np):
            role, regle = 'repere', 'repère (« après », « avant », « sous », « entre », « au-dessus de »)'
        elif entre is not None and role_prec == 'repere' and re.match(r'^\s*et\s*$', entre):
            role, regle = 'repere', 'repère (« entre « … » et « … » »)'
        elif not avant.strip() and re.match(r'^\s*(?::|,\s*ligne\b)', apres) and ctx.get('debut_de_ligne'):
            role, regle = 'repere', 'rubrique en tête de ligne (« « X » : … »)'
        elif re.search(r'\bligne\s*$', avant) and re.match(r'^\s*:', apres):
            role, regle = 'repere', 'ligne repère (« ligne « X » : … »)'
        elif not avant.strip() or re.match(r'^\s*puis\s*$', avant):
            role, regle = 'present', 'texte seul en tête de proposition'
        elif FENTE.search(avant_np) or re.search(r'(?:tels quels|telles quelles)\s*\(\s*$', avant):
            role, regle = 'present', 'texte d’un élément nommé (titre, bouton, case, aide, lien, ligne, rangée…) ou après « : »'
        elif entre is not None and role_prec in ('present', 'parti') and LIAISON.match(entre):
            role, regle = role_prec, 'suite d’une liste (« , », « et », « puis », « · », « = »)'
            if role == 'parti':
                mode = next((v.get('mode') for v in reversed(verifs) if v['quoi'] == 'parti'), 'tous')
        if role is None:
            non_lus.append({'ligne': num, 'texte': '« %s »' % q, 'raison': 'rôle du texte non lu dans « %s »' % ns(recoller(cl))[:220]})
            role_prec = None
            continue
        role_prec = role
        v = {'quoi': role, 'texte': q, 'ligne': num, 'regle': regle}
        if role == 'parti':
            v['mode'] = mode or 'tous'
            v['n'] = n_fois if v['mode'] == 'un' else None
        if role == 'present' and deux_fois and re.search(r'→\s*$', avant):
            v['au_moins'] = 2
        verifs.append(v)
    # code
    for j, c in enumerate(codes):
        jeton = '⟦%d⟧' % j
        pos = tb.find(jeton)
        avant, apres = tb[:pos], tb[pos + len(jeton):]
        retire_ici = herite or retrait_debut or (pos_retire is not None and pos > pos_retire) or c_est_celle
        if c == '<title>':
            m = re.match(r'^\s*:\s*inchangé', apres)
            if m:
                verifs.append({'quoi': 'title', 'inchange': True, 'ligne': num, 'regle': '`<title>` : inchangé'})
            else:
                non_lus.append({'ligne': num, 'texte': '`<title>`', 'raison': '`<title>` non lu'})
            continue
        if j in paires_code:
            if paires_code[j] == 'a':
                verifs.append({'quoi': 'balisage_parti', 'texte': c, 'ligne': num, 'mode': 'un' if ELEMENT.search(avant) else 'tous',
                               'n': 1, 'regle': 'côté « a » de `a` → `b`'})
            else:
                verifs.append({'quoi': 'balisage_present', 'texte': c, 'ligne': num, 'regle': 'côté « b » de `a` → `b`'})
            continue
        if c.startswith('<') and retire_ici:
            motif = c.split('…')[0]
            verifs.append({'quoi': 'balisage_parti', 'texte': motif, 'ligne': num, 'mode': 'un', 'n': 1,
                           'regle': 'code d’un élément retiré'})
            interne = ns(re.sub(r'<[^>]+>', ' ', motif))
            if len(interne) >= 3:
                verifs.append({'quoi': 'parti', 'texte': interne, 'ligne': num, 'mode': 'un', 'n': 1, 'regle': 'texte du code d’un élément retiré'})
            continue
        if c.startswith('<') and (re.match(r'^\s*,\s*qui reste\b', apres) or re.search(r':\s*$', sans_parentheses(avant))):
            verifs.append({'quoi': 'balisage_present', 'texte': c, 'ligne': num,
                           'regle': 'code après « : » ou « `…`, qui reste » (« … » : n’importe quel code)'})
            continue
        if re.fullmatch(r'href="[^"]*"', c) or (c.startswith('#') and re.search(r'lien vers\s*$', avant)):
            href = c[6:-1] if c.startswith('href=') else c
            cibles = []
            m_aj = re.search(r'⟪(\d+)⟫ s%sajoute entre ⟪\d+⟫ et ⟪\d+⟫' % APOS, tb)
            if c.startswith('#') and m_aj:
                cibles = [quotes[int(m_aj.group(1))]]
            elif re.search(r'en lien,\s*$', avant):
                m = re.findall(r'⟪(\d+)⟫\s*en lien,\s*$', avant)
                cibles = [quotes[int(m[-1])]] if m else []
            elif re.search(r'liens?,?\s*$', avant):
                cibles = [quotes[int(n)] for n in re.findall(r'⟪(\d+)⟫', apres)]
            elif re.search(r'lien vers\s*$', avant) or re.search(r'\(\s*$', avant):
                m = re.findall(r'⟪(\d+)⟫', avant)
                cibles = [quotes[int(m[-1])]] if m else []
            if not cibles:
                non_lus.append({'ligne': num, 'texte': '`%s`' % c, 'raison': 'lien sans texte lu'})
            for t in cibles:
                verifs.append({'quoi': 'lien', 'texte': t, 'href': href, 'ligne': num, 'regle': 'lien « X » (`href=…`)'})
            m = re.search(r'⟪(\d+)⟫ s%sajoute entre ⟪(\d+)⟫ et ⟪(\d+)⟫' % APOS, tb)
            if c.startswith('#') and m:
                verifs.append({'quoi': 'lien_entre', 'texte': quotes[int(m.group(1))], 'href': href,
                               'entre': [quotes[int(m.group(2))], quotes[int(m.group(3))]], 'ligne': num,
                               'regle': '« X » s’ajoute entre « A » et « B », lien vers `#…`'})
            continue
        if re.fullmatch(r'[\w-]+="[^"]*"', c):
            verifs.append({'quoi': 'balisage_present', 'texte': c, 'ligne': num, 'regle': 'attribut nommé dans une ligne d’écran'})
            continue
        if re.fullmatch(r'\.[\w-]+', c) and re.search(r'\bdans\s*$', avant):
            pres = [v['texte'] for v in verifs if v['quoi'] == 'present']
            verifs.append({'quoi': 'conteneur', 'classe': c[1:], 'textes': pres, 'ligne': num, 'regle': 'textes « dans `.classe` »'})
            continue
        if c.startswith('<') and re.search(r'\(\s*$', avant) and re.match(r'^\s*\)', apres):
            verifs.append({'quoi': 'balisage_present' if not retire_ici else 'balisage_parti', 'texte': c.split('…')[0], 'ligne': num,
                           'mode': 'un', 'n': 1, 'regle': 'code entre parenthèses de l’élément nommé'})
            continue
        if re.fullmatch(r'[\w./-]+\.html|[\w./-]+/', c):
            continue  # page ou dossier cité : pour son aspect, ou comme source ; reste dans non_verifies avec la proposition
        non_lus.append({'ligne': num, 'texte': '`%s`' % c[:120], 'raison': 'code non lu dans « %s »' % ns(recoller(cl))[:160]})
    if 'dans cet ordre' in tb:
        pres = [v['texte'] for v in verifs if v['quoi'] == 'present']
        if len(pres) >= 2:
            verifs.append({'quoi': 'ordre', 'textes': pres, 'ligne': num, 'regle': '« dans cet ordre »'})
    est_retrait = bool(retrait_debut or m_retire or (retrait_fin and dans_queue))
    return verifs, non_lus, est_retrait


MOTS_LUS = set('''le la les l un une des de du d et à au aux en dans sous sur avec puis ou par pour son sa ses leur leurs ce cette
ces qui que dont tout toute tous chacune chacun même c est celle celui
titre sous-titre étiquette champ champs aide bouton boutons radio case cases lien liens note rangée rangées ligne lignes
texte textes groupe bloc nouveau carte tableau colonnes liste fenêtre ouverte page paragraphe entrée étape
retiré retirés retirée retirées retire retire-le retirent est sont se ne pas recopie reste restent tel telle tels telles quel
quelle quels quelles devient choisi choisie place après avant entre juste au-dessus ajout ajouté ajoutés ajoutées changé change
changent écran ajoute s’ajoute rien autre vers href
'''.split())


def reste_non_verifie(cl):
    """Mots d'une proposition hors des textes, du code, de son intitulé et des mots que lit lire_proposition()."""
    t = gabarit(cl)
    t = re.sub(r'^\s*[^⟪⟦:]{1,60}:\s*', ' ', t) if re.match(r'^\s*[^⟪⟦:]{1,60}:', t) else t
    t = re.sub(r'⟪\d+⟫|⟦\d+⟧', ' ', t)
    out = []
    for m in re.findall(r'[\w’\'%-]+', t):
        coeur = re.sub(r'^[ldsnc][’\']', '', m.lower()).strip('’\'')
        if coeur and coeur not in MOTS_LUS:
            out.append(m)
    return out


# ------------------------------------------------------------------ lignes du fichier
def elements(lignes, debut):
    """Lignes d'un bloc en éléments {'num', 'retrait', 'puce' ('-', 'n.' ou ''), 'texte'} ; une ligne en retrait sans puce
    prolonge l'élément d'avant."""
    out = []
    for k, l in enumerate(lignes):
        num = debut + k
        if not l.strip():
            continue
        m = re.match(r'^(\s*)(?:(-)|(\d+)\.)\s+(.*)$', l)
        if m:
            out.append({'num': num, 'retrait': len(m.group(1)), 'puce': m.group(2) or (m.group(3) + '.'), 'texte': m.group(4)})
        elif out and l.startswith(' ') and out[-1]['puce']:
            out[-1]['texte'] += ' ' + l.strip()
        else:
            out.append({'num': num, 'retrait': -1, 'puce': '', 'texte': l.strip()})
    return out


def enfants(its, i):
    """Éléments plus en retrait qui suivent l'élément i (tous les niveaux)."""
    r0 = its[i]['retrait']
    out = []
    for x in its[i + 1:]:
        if x['retrait'] <= r0:
            break
        out.append(x)
    return out


def ligne_de_bande(x, num):
    m = re.fullmatch(r'`<li>(.*)</li>`\s*', x.strip())
    if m:
        return {'li': m.group(1), 'ligne': num}
    if re.fullmatch(r'\*\(les lignes de la bande d%sorigine, telles quelles\)\*' % APOS, x.strip()):
        return {'lignes_d_origine': True, 'ligne': num}
    m = re.fullmatch(r'La ligne (\d+) de ([\w.-]+), telle quelle\.?', x.strip())
    if m:
        return {'renvoi_ligne': int(m.group(1)), 'renvoi_page': m.group(2), 'ligne': num}
    return None


def lire_ecran(its, page, ctx_base=None):
    """Lignes d'écran, chacune avec ses sous-lignes : une sous-ligne d'une ligne qui retire un élément part avec lui."""
    i = 0
    while i < len(its):
        x = its[i]
        ctx = dict(ctx_base or {})
        sous = enfants(its, i)
        retrait_ici = False
        try:
            ms = morceaux(x['texte'])
        except ValueError as e:
            page['non_lus'].append({'ligne': x['num'], 'texte': x['texte'], 'raison': 'ligne illisible : %s' % e})
            ms = None
        if ms is not None:
            if not any(k != 't' for k, _ in ms):
                if sous and x['texte'].rstrip().endswith(':'):
                    reste = ns(re.sub(r':\s*$', '', x['texte']))
                    if re.search(r'\(.*\)', reste):
                        page['non_verifies'].append({'ligne': x['num'], 'texte': x['texte'], 'mots': 'intitulé de sous-lignes'})
                elif ctx.get('retrait'):
                    page['non_verifies'].append({'ligne': x['num'], 'texte': x['texte'], 'mots': 'sous-ligne d’un élément retiré, sans texte entre « »'})
                else:
                    page['non_lus'].append({'ligne': x['num'], 'texte': x['texte'], 'raison': 'ni texte entre « » ni code : rien à vérifier'})
            else:
                premiere, prec_retrait = True, False
                for cl in propositions(ms):
                    ctx['debut_de_ligne'] = premiere
                    ctx['prec_retrait'] = prec_retrait
                    premiere = False
                    v, nl, est_retrait = lire_proposition(cl, x['num'], ctx)
                    prec_retrait = est_retrait
                    retrait_ici = retrait_ici or est_retrait
                    for y in v:
                        if y['quoi'] == 'title':
                            page['title'] = {'inchange': True, 'ligne': y['ligne']}
                        else:
                            page['verifs'].append(y)
                    page['non_lus'] += nl
                    autres = reste_non_verifie(cl)
                    if autres:
                        page['non_verifies'].append({'ligne': x['num'], 'texte': ns(recoller(cl)), 'mots': ' '.join(autres)})
        if sous:
            ctx_e = dict(ctx_base or {})
            if retrait_ici and re.search(r'(?:Il contient|contient)\s*:\s*$', x['texte']):
                ctx_e['retrait'] = True
            lire_ecran(sous_niveau(sous), page, ctx_e)
        i += 1 + len(sous)


def sous_niveau(sous):
    """Les sous-lignes, ramenées à un même retrait de départ (pour que enfants() garde leur hiérarchie)."""
    return sous


def lire_galerie(its, page):
    g = {'sommaire': [], 'titres': [], 'cartes': [], 'apres_cartes_de': None, 'avant': None, 'ligne': None}
    for i, x in enumerate(its):
        if x['retrait'] != 0:
            continue
        t = x['texte']
        sous = enfants(its, i)
        if t.startswith('Galerie'):
            continue
        if t.startswith('Chapeau'):
            lire_ecran([x], page)
            continue
        m = re.match(r'^Titre `<h3 id="([^"]+)">` : (.*)$', t)
        if m:
            page.setdefault('cible_h3', []).append(m.group(1))
            lire_ecran([dict(x, texte=m.group(2))], page)
            continue
        m = re.match(r'^Carte `([\w.-]+)`, phrase : (.*)$', t)
        if m:
            lire_ecran([dict(x, texte=m.group(2))], page)
            continue
        if t.startswith('Sommaire'):
            ancre = None
            m = re.search(r'après « ([^«»]*?) »', t)
            if m:
                ancre = m.group(1).rstrip('… ').strip()
            lis = re.findall(r'`(<li>[^`]*)`', t)
            if not lis:
                page['non_lus'].append({'ligne': x['num'], 'texte': t, 'raison': 'sommaire sans `<li>…</li>`'})
            for c in lis:
                g['sommaire'].append({'li': c, 'apres': ancre, 'ligne': x['num']})
                ancre = None
            continue
        if t.startswith('Groupe'):
            g['ligne'] = x['num']
            n_cartes0, n_titres0 = len(g['cartes']), len(g['titres'])
            m = re.search(r'après la dernière carte de ([\w.]+)', t)
            g['apres_cartes_de'] = m.group(1) if m else None
            g['avant'] = None
            m = re.search(r'avant la section « (.*?) » :', t)
            if m:
                g['avant'] = {'texte': m.group(1)}
            # W15 : la place se donne aussi par le début du titre `<h3 id="…"` de la section suivante
            m = re.search(r'avant `(<h[23][^`]*)`', t)
            if m:
                g['avant'] = {'code': m.group(1)}
            if not g['apres_cartes_de'] or not g['avant']:
                page['non_lus'].append({'ligne': x['num'], 'texte': t[:160], 'raison': 'place du groupe non lue (« après la dernière carte de … et avant … »)'})
            for m in re.finditer(r'un titre `<h3 id="([^"]+)">` dans le style des titres voisins, « (.*?) »(?=, puis | ?\.|$)', t):
                g['titres'].append({'id': m.group(1), 'texte': m.group(2), 'ligne': x['num'], 'pos': m.start()})
            for m in re.finditer(r'la carte `([\w.-]+)`((?:, (?:titre|étiquette|phrase) « [^«»]* »)*)', t):
                titre = re.search(r'titre « ([^«»]*) »', m.group(2))
                etiq = re.search(r'étiquette « ([^«»]*) »', m.group(2))
                phr = re.search(r'phrase « ([^«»]*) »', m.group(2))
                h3 = [h for h in g['titres'] if h['pos'] < m.start()]
                g['cartes'].append({'nom': m.group(1), 'titre': titre.group(1) if titre else None,
                                    'etiquette': etiq.group(1) if etiq else None, 'phrase': phr.group(1) if phr else None,
                                    'h3': h3[-1]['id'] if h3 else None, 'ligne': x['num']})
                if not titre:
                    page['non_lus'].append({'ligne': x['num'], 'texte': 'carte `%s`' % m.group(1), 'raison': 'la consigne ne donne pas le titre de la carte'})
            m = re.search(r'(?:puis )?(\w+) cartes `<section class="ecran" id="<nom>">` comme les cartes voisines \(([^)]*)\)', t)
            if m:
                etiq = re.search(r'étiquette « ([^«»]*) »', m.group(2))
                if 'Ouvrir la page' in m.group(2):
                    g['texte_du_lien'] = 'Ouvrir la page'
                if 'quatre figures' in m.group(2):
                    g['figures'] = 4
                for s in sous:
                    mp = re.fullmatch(r'([\w.-]+) · « ([^«»]*) » · phrase « (.*) » ?[;.]?', s['texte'])
                    mm = mp or re.fullmatch(r'([\w.-]+) · « (.*) » ?[;.]?', s['texte'])
                    if mm:
                        g['cartes'].append({'nom': mm.group(1), 'titre': mm.group(2), 'etiquette': etiq.group(1) if etiq else None,
                                            'phrase': mp.group(3) if mp else None,
                                            'h3': g['titres'][-1]['id'] if g['titres'] else None, 'ligne': s['num']})
                    else:
                        page['non_lus'].append({'ligne': s['num'], 'texte': s['texte'], 'raison': 'carte non lue'})
                attendues = {'deux': 2, 'trois': 3, 'quatre': 4, 'cinq': 5, 'six': 6, 'sept': 7}.get(m.group(1))
                if attendues != len(sous):
                    page['non_lus'].append({'ligne': x['num'], 'texte': m.group(0)[:120], 'raison': '%s cartes annoncées, %d lignes' % (m.group(1), len(sous))})
            # W15 : chaque carte et chaque titre de cette ligne gardent la place de cette ligne « Groupe »
            for c_ in g['cartes'][n_cartes0:]:
                c_['apres_cartes_de'], c_['avant'] = g['apres_cartes_de'], g['avant']
            for h in g['titres'][n_titres0:]:
                h['apres_cartes_de'], h['avant'] = g['apres_cartes_de'], g['avant']
            for h in g['titres']:
                h.pop('pos', None)
            if 'une phrase' in t or any(c_.get('phrase') is None for c_ in g['cartes']):
                page['non_verifies'].append({'ligne': x['num'], 'texte': 'la phrase de chaque carte', 'mots': 'la consigne ne la donne pas'})
            # W15 : chaque ligne « Groupe » doit donner au moins une carte ou un titre
            if len(g['cartes']) == n_cartes0 and len(g['titres']) == n_titres0:
                page['non_lus'].append({'ligne': x['num'], 'texte': t[:160], 'raison': 'aucune carte lue'})
            m = re.search(r'\(ses quatre images existent déjà[^)]*\)', t)
            if m:
                page['non_verifies'].append({'ligne': x['num'], 'texte': m.group(0),
                                             'mots': 'la page ne change pas : vérifié avec les pages hors plan'})
            continue
        page['non_lus'].append({'ligne': x['num'], 'texte': t, 'raison': 'ligne de galerie non lue'})
    if g['sommaire'] or g['titres'] or g['cartes']:
        page['galerie'] = g


def verifs_de_bande(p):
    """Consignes, « Bande » : une ligne « Changé · « a » → « b » » dit que « a » part de l'écran et que « b » y est ; une ligne
    « Retiré · « X » » dit que « X » part de l'écran. Ces textes s'ajoutent aux vérifications de la page, sauf s'ils y sont déjà."""
    import html as _html
    deja = {(v['quoi'], ns(v.get('texte', ''))) for v in p['verifs']}
    for b in p['bande']:
        if 'li' not in b:
            continue
        t = ns(_html.unescape(re.sub(r'<[^>]+>', '', b['li'])))
        m = re.match(r'^(Changé|Retiré)\s*·\s*(.*)$', t)
        if not m:
            continue
        try:
            ms = morceaux(m.group(2))
        except ValueError:
            p['non_lus'].append({'ligne': b['ligne'], 'texte': t[:160], 'raison': 'ligne de bande « %s » illisible' % m.group(1)})
            continue
        tb = gabarit(ms)
        quotes = [x for k, x in ms if k == 'q']
        nouv = []
        if m.group(1) == 'Changé':
            for mm in re.finditer(r'⟪(\d+)⟫\s*→\s*⟪(\d+)⟫', tb):
                nouv.append({'quoi': 'parti', 'texte': quotes[int(mm.group(1))], 'mode': 'un', 'n': 1})
                nouv.append({'quoi': 'present', 'texte': quotes[int(mm.group(2))]})
        else:
            tete = re.split(r'[(;]', tb, maxsplit=1)[0]
            for n in re.findall(r'⟪(\d+)⟫', tete):
                nouv.append({'quoi': 'parti', 'texte': quotes[int(n)], 'mode': 'un', 'n': 1})
        for v in nouv:
            cle = (v['quoi'], ns(v['texte']))
            if cle in deja or ('parti', ns(v['texte'])) in deja and v['quoi'] == 'parti':
                continue
            deja.add(cle)
            v.update({'ligne': b['ligne'], 'regle': 'ligne « %s · … » de la bande' % m.group(1)})
            p['verifs'].append(v)


def nouvelle_page(lot, ident, titre, num):
    return {'lot': lot, 'id': ident, 'titre_section': titre, 'ligne': num, 'page': None, 'facon': None, 'depart': None,
            'origine': None, 'source': None, 'compte': None, 'title': None, 'sans_bande': False, 'marques_css': [], 'bande': [],
            'verifs': [], 'non_lus': [], 'non_verifies': []}


def lire_facon(x, sous, page, pages_du_bloc, autres_pages):
    """« Façon : <façon>. … » ; ou « Façon : » et une façon par page en sous-lignes (« claude pour … `…` », « copie pour … `…/` »)."""
    t, num = x['texte'], x['num']
    if re.fullmatch(r'Façon :', t.strip()) and sous:
        par_page = {}
        for s in sous:
            m = re.match(r'^(\w[\w-]*) pour (.*)$', s['texte'])
            if not m or m.group(1) not in FACONS:
                page['non_lus'].append({'ligne': s['num'], 'texte': s['texte'], 'raison': 'façon non lue'})
                continue
            cibles = []
            for c in re.findall(r'`([^`]+)`', m.group(2)):
                if c.endswith('.html'):
                    cibles += [p for p, _ in pages_du_bloc if p == c]
                elif c.endswith('/'):
                    cibles += [p for p, _ in pages_du_bloc if p.startswith(c)]
            if not cibles:
                page['non_lus'].append({'ligne': s['num'], 'texte': s['texte'], 'raison': 'pages de cette façon non trouvées'})
            for c in cibles:
                par_page[c] = m.group(1)
            if m.group(1) == 'copie' and re.search(r'recopiée de sa source', s['texte']):
                page['non_verifies'].append({'ligne': s['num'], 'texte': s['texte'], 'mots': 'source : la page de même nom, sans « images-module-1d/ »'})
        page['facon_par_page'] = par_page
        return
    m = re.match(r'^Façon : ([\w-]+)', t)
    if not m or m.group(1) not in FACONS:
        page['non_lus'].append({'ligne': num, 'texte': t, 'raison': 'façon inconnue'})
        return
    page['facon'] = m.group(1)
    m = re.search(r'`<title>` : « (.*?) »\.', t)
    if m:
        page['title'] = {'texte': m.group(1), 'ligne': num}
    elif re.search(r'`<title>` inchangé', t):
        page['title'] = {'inchange': True, 'ligne': num}
    if re.search(r'n%sa pas de bande : ajoute l%s`<aside>` et sa CSS' % (APOS, APOS), t):
        page['sans_bande'] = True
    m = re.search(r'comme (W15[a-z]-\d+)(?: pour l%s`<aside>` et la CSS)?' % APOS, t)
    if m:
        ref = next((p for p in autres_pages if p['id'] == m.group(1)), None)
        if ref is None:
            page['non_lus'].append({'ligne': num, 'texte': t, 'raison': 'page %s introuvable' % m.group(1)})
        else:
            page['sans_bande'] = ref['sans_bande']
    for c in re.findall(r'`(\.marque(?:--[\w-]+)?)`', t):
        page['marques_css'].append(c[1:])
    reste = re.sub(r'^Façon : [\w-]+[.,]?\s*(?:\([^)]*\)\.?)?', '', t)
    reste = re.sub(r'`<title>` : « .*? »\.|`<title>` inchangé\.?', '', reste)
    reste = re.sub(r"La page (?:d['’]origine|de départ) n['’]a pas de bande : ajoute l['’]`<aside>` et sa CSS \(voir « Pages sans bande »\)"
                   r"|comme W15[a-z]-\d+(?: pour l['’]`<aside>` et la CSS)?", '', reste)
    reste = re.sub(r",? et (?:la règle )?`\.marque[^`]*`(?:, `\.marque[^`]*`)*(?: si elle manque)?\.?", '', reste)
    reste = re.sub(r"Ajoute `\.marque` et `\.marque--[\w-]+` si elles manquent\.", '', reste)
    if ns(reste).strip(' .,'):
        page['non_verifies'].append({'ligne': num, 'texte': ns(reste), 'mots': 'précision de la façon'})


def lire_bloc_page(lot, ident, titre, num0, lignes, pages_du_lot):
    """Une sous-section « ### W15x-n · … » : une page, une galerie, ou des pages corrigées."""
    its = elements(lignes, num0 + 1)
    page = nouvelle_page(lot, ident, titre, num0)
    corrigees = []
    bandes_par_page = {}
    inconnues = []
    for x in its:
        m = re.match(r'^Page corrigée : `([^`]+)`\s*$', x['texte'])
        if x['retrait'] == 0 and m:
            corrigees.append((m.group(1), x['num']))
    i = 0
    while i < len(its):
        x = its[i]
        sous = enfants(its, i)
        t = x['texte']
        i += 1 + len(sous) if x['retrait'] >= 0 else 1
        if x['puce'] == '':
            lire_paragraphe(x, page)
            continue
        m = re.match(r'^(Départ|Page nouvelle|Page corrigée|Galerie) : `([^`]+)`\s*$', t)
        if m:
            cle, chemin = m.group(1), m.group(2)
            if cle == 'Départ':
                page['depart'] = chemin
            elif cle == 'Page nouvelle':
                page['page'] = chemin
            elif cle == 'Galerie':
                page['page'], page['facon'] = chemin, 'galerie'
            continue
        if t.startswith('Façon :'):
            lire_facon(x, sous, page, corrigees, pages_du_lot)
            continue
        if re.match(r'^(Compte|Scène|Données) :', t):
            if t.startswith('Compte'):
                page['compte'] = t[len('Compte : '):]
            page['non_verifies'].append({'ligne': x['num'], 'texte': t, 'mots': 'compte, scène ou données : la porte ne les vérifie pas'})
            continue
        if t.startswith('Écran'):
            m = re.match(r'^Écran\s*(.*?)\s*:\s*(.*)$', t)
            entete, corps = (m.group(1), m.group(2)) if m else (t[len('Écran'):], '')
            entete = entete.strip(' ,')
            if entete and not re.search(r'[«`]', entete):
                page['non_verifies'].append({'ligne': x['num'], 'texte': entete, 'mots': 'intitulé de l’écran'})
            elif entete:
                lire_ecran([{'num': x['num'], 'texte': entete, 'retrait': 0, 'puce': '-'}], page)
            if corps:
                lire_ecran([{'num': x['num'], 'texte': corps, 'retrait': 0, 'puce': '-'}], page)
            lire_ecran(sous, page)
            continue
        m = re.match(r'^Bande(?: de `([^`]+)`)?(?:,? [^:]*)? :\s*$', t)
        if m:
            cible = m.group(1)
            lignes_b = []
            for y in sous:
                b = ligne_de_bande(y['texte'], y['num'])
                if b is None:
                    page['non_lus'].append({'ligne': y['num'], 'texte': y['texte'], 'raison': 'ligne de bande non lue'})
                    lignes_b.append({'illisible': True, 'ligne': y['num']})
                else:
                    lignes_b.append(b)
            if cible:
                bandes_par_page[cible] = lignes_b
            else:
                page['bande'] = lignes_b
            continue
        if t.startswith('Chapeau') or t.startswith('Sommaire') or t.startswith('Groupe') or t.startswith('Titre `<h3') \
                or t.startswith('Carte `'):
            continue  # lus par lire_galerie
        if re.match(r'^Ces deux pages ne changent pas :', t):
            noms = [s['texte'] for s in sous]
            page['non_verifies'].append({'ligne': x['num'], 'texte': t + ' ' + ' ; '.join(noms),
                                         'mots': 'pages hors plan : vérifié avec les pages hors plan'})
            continue
        inconnues.append({'ligne': x['num'], 'texte': t, 'raison': 'ligne non lue'})
    if page['facon'] == 'galerie':
        lire_galerie(its, page)
    else:
        page['non_lus'] += inconnues
    if corrigees:
        out = []
        par_page = page.pop('facon_par_page', {})
        for chemin, n in corrigees:
            p = copie_json(page)
            p['page'], p['ligne'] = chemin, n
            if chemin in par_page:
                p['facon'] = par_page[chemin]
            nom = chemin.split('/')[-1]
            propre = next((v for k, v in bandes_par_page.items() if k == chemin or k.split('/')[-1] == nom), None)
            if propre is not None:
                p['bande'] = copie_json(propre)
            elif bandes_par_page and p['facon'] != 'copie':
                p['bande'] = []
            if p['facon'] == 'copie':
                p['bande'] = []
                p['verifs'] = []
                p['title'] = None
                p['non_lus'] = []
                p['non_verifies'] = [n for n in p['non_verifies'] if n['mots'].startswith('source :')]
            out.append(p)
        # « La ligne 2 de R13.3, telle quelle »
        for p in out:
            for k, b in enumerate(p['bande']):
                if 'renvoi_ligne' in b:
                    src = [q for q in out if q['page'].split('/')[-1].startswith(b['renvoi_page'] + '-') and q['facon'] != 'copie']
                    lis = src[0]['bande'] if len(src) == 1 else []
                    if len(src) == 1 and 0 < b['renvoi_ligne'] <= len(lis) and 'li' in lis[b['renvoi_ligne'] - 1]:
                        p['bande'][k] = {'li': lis[b['renvoi_ligne'] - 1]['li'], 'ligne': b['ligne'],
                                         'renvoi': '%s, ligne %d' % (src[0]['page'], b['renvoi_ligne'])}
                    else:
                        p['bande'][k] = {'illisible': True, 'ligne': b['ligne']}
                        p['non_lus'].append({'ligne': b['ligne'], 'texte': 'La ligne %d de %s' % (b['renvoi_ligne'], b['renvoi_page']),
                                             'raison': 'renvoi non résolu'})
        return out
    if page['facon'] == 'part-a-creer':
        page['origine'], page['depart'] = page['depart'], None
    return [page]


def lire_paragraphe(x, page):
    """Paragraphe d'une sous-section : seules formes lues, « Façon claude, comme le lot W15e : retire l'élément `…`, puis ajoute à
    la fin de la bande la ligne des onglets de W15e, telle quelle. » et « Ces deux pages n'ont pas de « … ». »."""
    t = x['texte']
    try:
        ms = morceaux(t)
    except ValueError as e:
        page['non_lus'].append({'ligne': x['num'], 'texte': t, 'raison': 'illisible : %s' % e})
        return
    for cl in propositions(ms):
        tb = recoller(cl).strip()
        m = re.match(r'^Façon (\w[\w-]*), comme le lot (W15[a-z]) : retire l%sélément `([^`]+)`, puis ajoute à la fin de la bande la ligne '
                     r'des onglets de (W15[a-z]), telle quelle\.?$' % APOS, tb)
        if m and m.group(1) in FACONS:
            page['facon'] = m.group(1)
            page['verifs'].append({'quoi': 'balisage_parti', 'texte': m.group(3).split('…')[0], 'ligne': x['num'], 'mode': 'un', 'n': 1,
                                   'regle': 'retire l’élément `…`'})
            page['bande_de'] = {'lot': m.group(4), 'ligne_des': 'onglets', 'ligne': x['num']}
            continue
        m = re.match(r'^Ces deux pages n%sont pas de « (.*) »\.?$' % APOS, tb)
        if m:
            page['verifs'].append({'quoi': 'parti', 'texte': m.group(1), 'mode': 'zero', 'n': None, 'ligne': x['num'],
                                   'regle': 'constat « n’ont pas de « … » »'})
            continue
        page['non_lus'].append({'ligne': x['num'], 'texte': tb, 'raison': 'paragraphe non lu'})


def lire_lot_sans_sections(lot, lignes, num0, intro):
    """Lot sans sous-section (W15e) : « - Page corrigée : `…` », « Sur chaque page : », « En plus, sur `…` : »."""
    its = elements(lignes, num0)
    pages, notes = [], []
    m = re.search(r'façon (\w[\w-]*)', intro)
    facon = m.group(1) if m and m.group(1) in FACONS else None
    portee = None
    communs = nouvelle_page(lot, 'commun', '', num0)
    par_page = {}
    i = 0
    while i < len(its):
        x = its[i]
        sous = enfants(its, i) if x['retrait'] >= 0 else []
        i += 1 + len(sous)
        t = x['texte']
        m = re.match(r'^Page corrigée : `([^`]+)`\s*$', t)
        if m:
            p = nouvelle_page(lot, '%s-%d' % (lot, len(pages) + 1), 'page corrigée', x['num'])
            p['page'], p['facon'] = m.group(1), facon
            if facon is None:
                p['non_lus'].append({'ligne': x['num'], 'texte': intro, 'raison': 'façon du lot non lue'})
            pages.append(p)
            continue
        if x['puce'] == '':
            if re.fullmatch(r'Sur chaque page :', t):
                portee = 'toutes'
                continue
            m = re.fullmatch(r'En plus, sur (.*) :', t)
            if m:
                cibles = []
                for nm in re.findall(r'`([^`]+)`', m.group(1)):
                    trouve = [p for p in pages if p['page'].split('/')[-1][:-5] == nm]
                    if len(trouve) != 1:
                        notes.append({'ligne': x['num'], 'texte': nm, 'raison': 'page « %s » introuvable dans le lot' % nm})
                    cibles += trouve
                portee = [p['page'] for p in cibles]
                continue
            notes.append({'ligne': x['num'], 'texte': t, 'raison': 'paragraphe du lot non lu'})
            portee = None
            continue
        if portee is None:
            notes.append({'ligne': x['num'], 'texte': t, 'raison': 'ligne hors de « Sur chaque page » et de « En plus, sur … »'})
            continue
        tmp = nouvelle_page(lot, 'tmp', '', x['num'])
        m = re.match(r'^Bande, (à la fin|après la ligne des onglets) : (`<li>.*</li>`)\s*$', t)
        if t.startswith('Bande'):
            b = ligne_de_bande(m.group(2), x['num']) if m else None
            if b is None:
                tmp['non_lus'].append({'ligne': x['num'], 'texte': t, 'raison': 'ligne de bande non lue'})
                tmp['bande'].append({'illisible': True, 'ligne': x['num']})
            else:
                b['place'] = m.group(1)
                if portee == 'toutes':
                    b['commune'] = True
                tmp['bande'].append(b)
        elif t.startswith('Retiré'):
            lire_ecran([x] + sous, tmp)
        else:
            tmp['non_lus'].append({'ligne': x['num'], 'texte': t, 'raison': 'ligne non lue'})
        for d in ([communs] if portee == 'toutes' else [par_page.setdefault(pg, nouvelle_page(lot, pg, '', 0)) for pg in portee]):
            for k in ('verifs', 'non_lus', 'non_verifies', 'bande'):
                d[k] += copie_json(tmp[k])
    for p in pages:
        d = par_page.get(p['page'], nouvelle_page(lot, '', '', 0))
        for k in ('verifs', 'non_lus', 'non_verifies', 'bande'):
            p[k] = p[k] + copie_json(communs[k]) + copie_json(d[k])
    return pages, notes


def facons_du_lot(lot, lignes, num0, notes):
    """Façons propres à un lot, dans son introduction : « **part** (…) : … leur page d'origine, `A` ou `B`, ne change pas. »"""
    out = {}
    its = elements(lignes, num0)
    for i, x in enumerate(its):
        m = re.match(r'^\*\*([\w-]+)\*\*', x['texte'])
        if not m or x['retrait'] != 0:
            continue
        tout = ' '.join([x['texte']] + [s['texte'] for s in enfants(its, i)])
        f = {'ligne': x['num']}
        m2 = re.search(r'leur page d%sorigine, ((?:`[^`]+`(?:, | ou | et )?)+), ne change pas' % APOS, tout)
        if m2:
            f['origines'] = re.findall(r'`([^`]+)`', m2.group(1))
        if re.search(r'identique, octet pour octet, à sa source', tout):
            f['identique_a_sa_source'] = True
        if re.search(r'chaque `<li>` de leur bande reste identique, octet pour octet, à sa place', tout):
            f['bande_d_avant_telle_quelle'] = True
        out[m.group(1)] = f
    return out


def origine_par_nom(page, candidates):
    """images-module-1d/<dossier>-<nom>.html → <dossier>/<nom>.html, parmi les pages citées par la consigne."""
    m = re.match(r'images-module-1d/(images-(?:module|remises)-[0-9a-z]+)-(.*)$', page or '')
    if not m:
        return None
    voulu = m.group(1) + '/' + m.group(2)
    return voulu if (candidates is None or voulu in candidates) else None


def main():
    brut = open(CONSIGNES, 'rb').read()
    L = brut.decode('utf-8').split('\n')
    plan = {'source': CONSIGNES, 'sha256': hashlib.sha256(brut).hexdigest(),
            'genere_le': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
            'base': 'c34554af', 'ordre_des_lots': [], 'titres_des_lots': {}, 'lots': {}, 'notes_des_lots': {}, 'facons_des_lots': {},
            'pages_sans_bande': [], 'regles_marques': {}, 'en_tete_lisezmoi': None}
    for i, l in enumerate(L, 1):
        if l.startswith('- **Pages sans bande**'):
            plan['pages_sans_bande'] = re.findall(r'`([^`]+\.html)`', l.split(') :')[0])
            m = re.search(r'règles CSS dont le sélecteur commence par `(\.[\w-]+)` de `([^`]+)`', l)
            if m:
                plan['css_annotation'] = {'prefixe': m.group(1), 'depuis': m.group(2), 'ligne': i}
            m = re.search(r'titre « (.*?) »', l)
            if m:
                plan['titre_annotation'] = m.group(1)
            m = re.search(r'`(<aside class="annotation"[^`]*>)`', l)
            if m:
                plan['aside_annotation'] = m.group(1)
            m = re.search(r'`(<ul class="annotation__liste">)`', l)
            if m:
                plan['liste_annotation'] = m.group(1)
            m = re.search(r'juste après la balise `(<body[^`]*)`, avant `(<div id="app">)`', l)
            if m:
                plan['place_annotation'] = {'apres': m.group(1), 'avant': m.group(2)}
        m = re.match(r'^\s+- `(\.marque(?:--([\w-]+))?)\{([^`]*)\}`\s*$', l)
        if m:
            plan['regles_marques'][m.group(2) or 'marque'] = '%s{%s}' % (m.group(1), m.group(3))
        m = re.search(r"l['’]en-tête est exactement `(\|[^`]*\|)`", l)
        if m:
            plan['en_tete_lisezmoi'] = m.group(1)
    debuts = [(i, m.group(1)) for i, l in enumerate(L) if (m := re.match(r'^## Lot (W15[a-z])\s*$', l))]
    fin_lots = next((i for i, l in enumerate(L) if l.startswith('## Ton compte rendu')), len(L))
    for k, (i0, lot) in enumerate(debuts):
        i1 = debuts[k + 1][0] if k + 1 < len(debuts) else fin_lots
        sec = L[i0 + 1:i1]
        while sec and sec[-1].strip() in ('', '---'):
            sec.pop()
        plan['ordre_des_lots'].append(lot)
        sous = [j for j, l in enumerate(sec) if re.match(r'^### ', l)]
        avant_sections = sec[:sous[0]] if sous else sec
        j_intro = next((j for j, l in enumerate(avant_sections) if l.strip()), 0)
        intro = avant_sections[j_intro].strip() if avant_sections else ''
        plan['titres_des_lots'][lot] = intro
        notes, pages = [], []
        if not sous:
            pages, notes = lire_lot_sans_sections(lot, sec[j_intro + 1:], i0 + 2 + j_intro + 1, intro)
        else:
            facons = facons_du_lot(lot, sec[j_intro + 1:sous[0]], i0 + 2 + j_intro + 1, notes)
            if facons:
                plan['facons_des_lots'][lot] = facons
            for j, l in enumerate(sec[j_intro + 1:sous[0]]):
                if l.strip():
                    notes.append({'ligne': i0 + 2 + j_intro + 1 + j, 'texte': l.strip(),
                                  'raison': 'ligne du lot, hors des pages : non vérifiée' + (' (façons du lot : lues)' if l.lstrip().startswith(('- **', '  - ')) and facons else '')})
            for n, j in enumerate(sous):
                j1 = sous[n + 1] if n + 1 < len(sous) else len(sec)
                m = re.match(r'^### (W15[a-z]-\d+) · (.*)$', sec[j])
                if not m:
                    notes.append({'ligne': i0 + 2 + j, 'texte': sec[j], 'raison': 'sous-section non lue'})
                    continue
                pages += lire_bloc_page(lot, m.group(1), m.group(2), i0 + 2 + j, sec[j + 1:j1], pages)
        plan['lots'][lot] = pages
        plan['notes_des_lots'][lot] = notes
    # façons propres au lot : origine d'une page « part », source d'une « copie »
    for lot, pages in plan['lots'].items():
        fl = plan['facons_des_lots'].get(lot, {})
        for p in pages:
            if p['facon'] == 'part':
                origines = fl.get('part', {}).get('origines')
                p['origine'] = origine_par_nom(p['page'], origines)
                if not p['origine']:
                    p['non_lus'].append({'ligne': p['ligne'], 'texte': p['page'], 'raison': 'page d’origine de la page « part » non lue'})
            if p['facon'] == 'copie':
                sources = [q['page'] for q in pages if q['facon'] == 'claude']
                p['source'] = origine_par_nom(p['page'], sources)
                if not p['source'] or not fl.get('copie', {}).get('identique_a_sa_source'):
                    p['non_lus'].append({'ligne': p['ligne'], 'texte': p['page'], 'raison': 'source de la copie non lue'})
    # « la ligne des onglets de W15e »
    for lot, pages in plan['lots'].items():
        for p in pages:
            r = p.pop('bande_de', None)
            if not r:
                continue
            lignes = []
            for q in plan['lots'].get(r['lot'], []):
                for b in q['bande']:
                    if b.get('commune') and r['ligne_des'] in b.get('li', '') and b['li'] not in lignes:
                        lignes.append(b['li'])
            if len(lignes) != 1:
                p['non_lus'].append({'ligne': r['ligne'], 'texte': 'la ligne des %s de %s' % (r['ligne_des'], r['lot']),
                                     'raison': '%d ligne(s) trouvée(s) dans %s, une attendue' % (len(lignes), r['lot'])})
                p['bande'].append({'illisible': True, 'ligne': r['ligne']})
            else:
                p['bande'].append({'li': lignes[0], 'ligne': r['ligne'], 'renvoi': r['lot']})
    # contrôles de la lecture
    for lot, pages in plan['lots'].items():
        for p in pages:
            for b in p['bande']:
                b.pop('commune', None)
            if p['facon'] not in ('galerie', 'copie'):
                verifs_de_bande(p)
            if not p['page']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'chemin de la page non lu'})
            if not p['facon']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'façon non lue'})
            if p['facon'] in ('ajout-a-part', 'nouveau') and not p['depart']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'page de départ non lue'})
            if p['facon'] == 'part-a-creer' and not p['origine']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'page d’origine non lue'})
            if p['facon'] in NOUVELLES and not p['title']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': '`<title>` non lu'})
            if p['facon'] not in ('galerie', 'copie') and not p['bande']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'aucune ligne de bande lue'})
            p['bande_incomplete'] = any(b.get('illisible') for b in p['bande']) or (p['facon'] not in ('galerie', 'copie') and not p['bande'])
            premiere = p['bande'][0].get('li', '') if p['bande'] else ''
            m = re.match(r'<b class="marque marque--([\w-]+)">', premiere)
            p['marque'] = m.group(1) if m and p['facon'] in NOUVELLES else None
            if p['facon'] in NOUVELLES and not p['marque']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': premiere[:80], 'raison': 'première ligne de bande sans marque'})
            if p['depart'] in plan['pages_sans_bande'] or p['origine'] in plan['pages_sans_bande']:
                if not p['sans_bande']:
                    p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'],
                                         'raison': 'page de départ sans bande, mais la façon ne dit pas d’ajouter l’`<aside>`'})
                p['sans_bande'] = True
            if p['facon'] in ('galerie',) and not p.get('galerie') and not p['verifs']:
                p['non_lus'].append({'ligne': p['ligne'], 'texte': p['id'], 'raison': 'galerie sans rien à vérifier'})
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    with open(SORTIE, 'w', encoding='utf-8') as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write('\n')
    ecrire_compte_rendu(plan)


def ecrire_compte_rendu(plan):
    out = ['Plan des lots W15 tiré de %s (sha256 %s…), écrit dans %s' % (CONSIGNES, plan['sha256'][:16], SORTIE),
           'Lots : %s' % ', '.join('%s (%d pages)' % (k, len(v)) for k, v in plan['lots'].items())]
    for lot, pages in plan['lots'].items():
        out.append('\n== %s : %s' % (lot, plan['titres_des_lots'][lot][:150]))
        if lot in plan['facons_des_lots']:
            out.append('  façons du lot : %s' % json.dumps(plan['facons_des_lots'][lot], ensure_ascii=False))
        for n in plan['notes_des_lots'][lot]:
            out.append('  note du lot, l. %d : %s · %s' % (n['ligne'], n['raison'], ns(n['texte'])[:150]))
        for p in pages:
            tt = p['title'] or {}
            out.append('\n-- %s %s · %s · départ %s · origine %s · source %s · title %s · marque %s · sans bande %s%s' % (
                p['id'], p['page'], p['facon'], p['depart'], p['origine'], p['source'],
                tt.get('texte', 'inchangé' if tt.get('inchange') else None), p['marque'], p['sans_bande'],
                ' · BANDE INCOMPLÈTE' if p['bande_incomplete'] else ''))
            for b in p['bande']:
                quoi = ('(lignes de la bande d’origine)' if b.get('lignes_d_origine') else '(illisible)' if b.get('illisible')
                        else b['li'][:110] + (' [renvoi : %s]' % b['renvoi'] if b.get('renvoi') else ''))
                out.append('   bande l. %d : %s' % (b['ligne'], quoi))
            for v in p['verifs']:
                quoi = v['quoi'] + ('(%s%s)' % (v['mode'], ', n=%s' % v['n'] if v.get('n') else '') if v['quoi'] in ('parti', 'balisage_parti') else '')
                txt_v = v.get('texte') or ' / '.join(v.get('textes', []))
                extra = (' href=%s' % v['href'] if v.get('href') else '') + (' entre %s' % v['entre'] if v.get('entre') else '')
                out.append('   l. %d %-22s « %s »%s   [%s]' % (v['ligne'], quoi, ns(txt_v)[:100], extra, v['regle'][:70]))
            g = p.get('galerie')
            if g:
                out.append('   galerie : après les cartes de %s, avant %s' % (g['apres_cartes_de'], g['avant']))
                for s in g['sommaire']:
                    out.append('   sommaire (après « %s ») : %s' % (s['apres'], s['li']))
                for h in g['titres']:
                    out.append('   titre h3 #%s : « %s »' % (h['id'], h['texte'][:110]))
                for c in g['cartes']:
                    out.append('   carte %s · titre « %s » · étiquette « %s » · sous #%s' % (c['nom'], c['titre'], c['etiquette'], c['h3']))
            for n in p['non_lus']:
                out.append('   NON LU l. %d : %s · %s' % (n['ligne'], n['raison'], ns(n['texte'])[:160]))
            for n in p['non_verifies']:
                out.append('   non vérifié l. %d : %s   [%s]' % (n['ligne'], ns(n['texte'])[:120], n['mots'][:90]))
    with open(COMPTE_RENDU, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    nl = sum(len(p['non_lus']) for v in plan['lots'].values() for p in v)
    print('%s : %d lots (%s), %d pages, %d vérifications, %d textes ou phrases non lus dans les pages, %d lignes de lot hors des '
          'pages ; détail : %s' % (SORTIE, len(plan['lots']), ', '.join(plan['lots']), sum(len(v) for v in plan['lots'].values()),
                                   sum(len(p['verifs']) for v in plan['lots'].values() for p in v), nl,
                                   sum(len(v) for v in plan['notes_des_lots'].values()), COMPTE_RENDU))


if __name__ == '__main__':
    main()

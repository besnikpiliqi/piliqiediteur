import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

ONE = open(AVANT + 'images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html', encoding='utf-8').read()
ONE_TAIL = coupe(ONE)[1]
ONE_SOUP = soup_of(ONE_TAIL)
BTN_ECHANGE = [b for b in buttons(section_by_title(ONE_SOUP, 'Décembre 2027')) if 'Ouvrir l’échange' in b][0]
BTN_DEMANDER = [b for b in buttons(section_by_title(ONE_SOUP, 'Décembre 2027')) if 'Demander les variables' in b][0]


def corps(sec, skip_notes=()):
    """convertit le contenu d'une carte (hors son titre) dans l'allure du modèle."""
    out = ''
    buf = []
    def flush():
        nonlocal out, buf
        if buf:
            out += kv([li_of(l) for l in buf]); buf = []
    for ch in sec.children:
        if not getattr(ch, 'name', None): continue
        cls = ch.get('class') or []
        if ch.name == 'div' and 'carte__tete' in cls: continue
        if ch.name == 'div' and 'ligne17' in cls:
            buf.append(ch); continue
        flush()
        if ch.name == 'p' and 'note17' in cls:
            out += str(ch)
        elif ch.name == 'ul' and 'liste13' in cls:
            out += str(ch)
        elif ch.name == 'div' and 'tab13' in cls:
            out += table_of(ch)
        elif ch.name == 'div' and 'barre17' in cls:
            out += acts([str(a) for a in ch.find_all('a', class_='bouton')])
        elif ch.name == 'div' and 'chiffres' in cls:
            pass
        else:
            raise ValueError('inconnu %s %s' % (ch.name, cls))
    flush()
    return out


def carte_de(sec, st=None, titre=None):
    t = titre if titre is not None else title_html(sec)
    body = corps(sec)
    if st:
        # la frise vient juste sous le titre
        body = steps(st) + body
    return '<section class="card"><div class="ch"><h3>%s</h3></div>%s</section>' % (t, body)


def callout(kind, head, text, btns=()):
    ico = {'warn': WARN, 'ok': OKI, 'bad': WARN, 'info': INFOI}[kind]
    p = '<p>%s</p>' % text if text else ''
    coa = '<div class="coa">%s</div>' % ''.join(btns) if btns else ''
    return '<div class="co %s">%s<div class="cot"><b>%s</b>%s%s</div></div>' % (kind, ico, head, p, coa)


def variables_attente(sec):
    ns = notes(sec)
    txt = re.sub(r'<[^>]+>', '', ns[0])
    head, rest = txt.split(' : ', 1)
    rest = rest[0].upper() + rest[1:]
    return '<section class="card"><div class="ch"><h3>%s</h3></div>%s%s%s</section>' % (
        title_html(sec), callout('warn', head, rest, buttons(sec)), ns[1], '')


def variables_recues(sec):
    ns = notes(sec)
    ok = re.sub(r'<[^>]+>', '', ns[0])
    tab = table_of(sec.find('div', class_='tab13'), tw_cls='tw var')
    attn = ''.join(ns[1:])
    return '<section class="card"><div class="ch"><h3>%s</h3></div>%s%s%s%s</section>' % (
        title_html(sec), callout('ok', ok, ''), tab, attn, acts(buttons(sec)))


def grid2(a, b):
    return '<div class="grid g2">%s%s</div>' % (a, b)


def tuiles_page(tail, sept=False):
    it = chiffres(tail)
    if sept:
        lib, val, det = it[0]
        it[0] = (lib, val, det + ' : 6 salariés et le président assimilé salarié')
    return tiles(it)


def refuse_btns(html_, labels, note):
    sp = soup_of(html_)
    for a in sp.find_all('a', class_='bouton'):
        if a.get_text().strip() in labels:
            for sv in a.find_all('svg'): sv.decompose()
            new = soup_of(refuse(a.get_text().strip(), note))
            a.replace_with(new)
    return str(sp)


def vue(nom, tail):
    sp = soup_of(tail)
    t = ''
    sept = nom in ('R18.2-paie-et-dsn-dsn-a-deposer', 'R18.2-paie-et-dsn-dsn-deposee', 'R18.2-paie-et-dsn-dsn-rejetee',
                   'R18.2-paie-et-dsn-depot-remplace', 'N18.2-apercu-compte-rendu-dsn-pdf')
    if nom in ('R18.2-paie-et-dsn-dsn-a-deposer', 'N18.2-apercu-compte-rendu-dsn-pdf', 'R18.2-paie-et-dsn-dsn-rejetee',
               'R18.2-paie-et-dsn-dsn-deposee', 'R18.2-paie-et-dsn-depot-remplace'):
        out = tuiles_page(tail, True)
        try:
            af = section_by_title(sp, 'À faire')
            out += carte_de(af)
        except KeyError:
            pass
        dsn = section_by_title(sp, 'DSN de novembre')
        if nom == 'R18.2-paie-et-dsn-dsn-deposee':
            st = [('done', 'Pièces de paie déposées le 26/11'), ('done', 'À déposer avant le 15/12'), ('done cur fin', 'Déposée (notée) le 13/12')]
        elif nom == 'R18.2-paie-et-dsn-dsn-rejetee':
            st = [('done', 'Pièces de paie déposées le 26/11'), ('done', 'À déposer avant le 15/12'), ('cur bad', 'Rejetée le 06/12')]
        elif nom == 'R18.2-paie-et-dsn-depot-remplace':
            st = [('done', 'Pièces de paie déposées le 02/12'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
        else:
            st = [('done', 'Pièces de paie déposées le 26/11'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
        dcard = carte_de(dsn, st)
        try:
            var = section_by_title(sp, 'Décembre 2027')
            vcard = variables_recues(var) if 'reçues' in var.get_text()[:60] else variables_attente(var)
            out += grid2(dcard, vcard)
        except KeyError:
            out += dcard
        out += carte_de(section_by_title(sp, 'Pièces de paie'))
        out += carte_de(section_by_title(sp, 'DSN des mois passés'))
        return out
    raise KeyError(nom)


def montant_comme(ex, centimes):
    """écrit un montant avec les mêmes séparateurs que l'exemple de la page."""
    m = re.match(r'^(\d+)(\D)(\d{3})(,\d\d)(\D+)€$', ex)
    return None


def vue2(nom, tail):
    sp = soup_of(tail)
    if nom == 'R18.2-paie-et-dsn-aucune-paie':
        out = tiles([('Salariés', '0', 'aucune paie ce mois'), ('Brut de novembre', '0,00\u00a0€', ''), ('Net du mois', '0,00\u00a0€', ''), ('Charges patronales', '0,00\u00a0€', '')])
        sec = sp.find('section', class_='carte')
        st = [('done', 'Aucune paie en novembre'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
        return out + carte_de(sec, st)
    if nom in ('N18.2-dsn-teletransmise-piliqi-option-question-q18-2', 'Q18.2-dsn-qui-depose-option-a'):
        out = ''
        ban = sp.find('div', class_='bandeau')
        if nom.startswith('Q18.2'):
            out += str(ban)
        out += tiles(chiffres(tail))
        sec = sp.find('section', class_='carte')
        st = [('done', 'Pièces de paie déposées'), ('done', 'À déposer avant le 15/12'), ('done cur fin', 'Télétransmise le 13/12')]
        c = carte_de(sec, st)
        c = refuse_btns(c, ('Télétransmettre la DSN', 'Noter le dépôt de la DSN'), '')
        c = c.replace('</div></section>', '<span class="refus-t">La DSN est déjà télétransmise : ce geste est refusé.</span></div></section>') if False else c
        return out + c
    if nom == 'R18.2-paie-et-dsn-proprietaire-sans-role':
        sec = sp.find('section', class_='carte')
        it = chiffres(tail)
        out = '<div class="ch"><h3>%s</h3></div>' % title_html(sec)
        out += tiles(it)
        ls = lignes(sec)
        cards = ''
        for l in ls:
            spans = l.find_all('span', recursive=False)
            lab = inner(spans[0])  # « DSN de novembre · Paris 11e »
            etat = chipify(inner(spans[1]))
            st = [('done', 'Pièces de paie déposées'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
            cards += '<section class="card"><div class="ch"><h3>%s</h3></div>%s%s</section>' % (
                lab, steps(st), kv(['<li><span><b>État</b></span><span>%s</span></li>' % etat]))
        out += '<div class="grid g2">%s</div>' % cards
        out += '<div class="co info">%s<div class="cot"><b>Totaux du mois et état des DSN seulement</b><p>%s</p></div></div>' % (
            INFOI, re.sub(r'<[^>]+>', '', notes(sec)[0]))
        return out
    if nom in ('R18.2-paie-et-dsn-etablissements-employeurs', 'R21.2-222-paie-et-dsn-pieces-d-un-salarie'):
        secs = sp.find_all('section', class_='carte')
        af, emp, paris, mont, vinc = secs[:5]
        sep = ONE_TAIL  # pour reprendre les séparateurs de nombres
        tot = [('Salariés', '5', 'effectif du mois'), ('Brut de novembre', '13\u202f000,00\u00a0€', 'deux établissements ouverts'),
               ('Net du mois', '9\u202f828,00\u00a0€', 'repris du journal de paie'), ('Charges patronales', '3\u202f900,00\u00a0€', 'au dépôt du journal')]
        out = tiles(tot)
        out += carte_de(af)
        out += carte_de(emp)
        def etab(sec):
            tit = title_html(sec)
            ls = [li_of(l) for l in lignes(sec)]
            st = [('done', 'Pièces de paie déposées'), ('cur', 'À déposer avant le 15/12'), ('', 'Déposée (notée)')]
            btns = acts([str(a) for a in sec.find_all('a', class_='bouton')])
            dsn = '<section class="card"><div class="ch"><h3>DSN de novembre · échéance le 15/12</h3></div>%s%s%s</section>' % (steps(st), kv(ls), btns)
            ns = soup_of(str(BTN_ECHANGE))
            var = ('<section class="card"><div class="ch"><h3>Décembre 2027 : variables</h3></div>%s%s</section>' % (
                callout('warn', 'En attente des variables de décembre', 'Le propriétaire les envoie par l’échange « Paie » : primes, heures supplémentaires, absences, entrée et sortie, salarié par salarié.', [BTN_ECHANGE]),
                '<p class="note17">N’indiquez jamais le motif médical d’une absence ni ne joignez de certificat.</p>'))
            return '<h3 class="etab-t">%s</h3>' % tit + grid2(dsn, var)
        out += etab(paris)
        out += etab(mont)
        out += carte_de(vinc)
        if nom.startswith('R21.2'):
            aj = sp.find('div', class_='ajout')
            sec = aj.find('section', class_='carte')
            body = ''.join(str(p) for p in sec.find_all('p', class_='note17')) + acts([str(a) for a in sec.find_all('a', class_='bouton')])
            out += '<section class="card"><div class="ch"><h3>Pièces d’un salarié</h3></div>%s</section>' % body
        return out
    raise KeyError(nom)

#!/usr/bin/env python3
# Lot W23 : redessine la liste du « Suivi des pièces » de sept pages, à la disposition de l'écran d'origine.
# Lance : python3 -I appliquer.py   (relit toujours la copie de avant/, jamais la page déjà corrigée)
import datetime
import html
import json
import re
import sys

EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23/'
ICO = json.load(open(W + 'icones.json'))

PAGES = [
    ('images-module-14/R14.1-suivi-des-pieces.html', 'R14.1-suivi-des-pieces.html', 'p1'),
    ('images-module-14/N14.1-ventes-et-achats-suivi-des-pieces.html', 'N14.1-ventes-et-achats-suivi-des-pieces.html', 'p2'),
    ('images-module-1d/images-module-14-N14.1-ventes-et-achats-suivi-des-pieces.html', 'images-module-14-N14.1-ventes-et-achats-suivi-des-pieces.html', 'p3'),
    ('images-module-14/R14.1-role-assistante.html', 'R14.1-role-assistante.html', 'p4'),
    ('images-module-14/R14.1-mois-sans-piece.html', 'R14.1-mois-sans-piece.html', 'p5'),
    ('images-module-14/R14.1-avant-votre-lien.html', 'R14.1-avant-votre-lien.html', 'p6'),
    ('images-module-14/R14.1-piece-et-questions.html', 'R14.1-piece-et-questions.html', 'p7'),
]

JOURS = ['lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi', 'dimanche']
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']


def ico(nom, taille=20):
    s = ICO[nom]
    return re.sub(r'width="\d+" height="\d+"', 'width="%d" height="%d"' % (taille, taille), s, count=1)


def jour_long(d):
    y, m, j = map(int, d.split('-'))
    dt = datetime.date(y, m, j)
    t = '%s %d %s %d' % (JOURS[dt.weekday()], j, MOIS[m - 1], y)
    return t[0].upper() + t[1:]


# ---------------------------------------------------------------- dates (sources : journal des achats du dossier 0655, ou choisies dans le mois)
D0655 = {('RB-NTE-2027-0412', 'Rachat'): '2027-11-02', ('F-2027-0988', "Facture d’achat"): '2027-11-03',
         ('RB-NTE-2027-0415', 'Rachat'): '2027-11-05', ('DV-NTE-2027-0031', 'Règlement du déposant'): '2027-11-08',
         ('F-2027-1011', "Facture d’achat"): '2027-11-12',
         ('RB-NTE-2027-0412', 'Paiement du rachat'): '2027-11-02',      # même jour que le rachat (espèces à la remise)
         ('TK-NTE-2027-008041', 'Encaissement'): '2027-11-23'}          # CHOISIE : aucune page ne la donne
D0427 = {('F-2027-0398', 'Charge'): '2027-11-08', ('F-2027-0412', 'Charge'): '2027-11-16', ('F-2027-0413', 'Charge'): '2027-11-22'}  # CHOISIES
D0512 = {('F-2026-0301', "Facture d’achat"): '2026-12-10', ('F-2026-0302', "Facture d’achat"): '2026-12-14',
         ('TK-HTL-2026-009001', 'Encaissement'): '2026-12-18'}          # CHOISIES

ETAB = {'p1': 'Nantes · Talensac', 'p2': 'Nantes · Talensac', 'p3': 'Nantes · Talensac', 'p4': 'Atelier Morel · Grands Champs', 'p6': 'Hôtel des Tilleuls'}
MOIS_PAGE = {'p1': 'novembre 2027', 'p2': 'novembre 2027', 'p3': 'novembre 2027', 'p4': 'novembre 2027', 'p5': 'septembre 2027', 'p6': 'décembre 2026'}

ICON_TYPE = {'Rachat': 'truck', "Facture d’achat": 'truck', 'Paiement du rachat': 'truck', 'Règlement du déposant': 'truck',
             'Charge': 'truck', 'Encaissement': 'banknotes'}


def txt(s):
    return html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<svg.*?</svg>', '', s, flags=re.S))).strip()


# ---------------------------------------------------------------- lecture des pièces de l'ancien tableau
def lire_tab13(region):
    out = []
    for r in region.split('<div class="tab13__ligne"')[1:]:
        p = {}
        p['coche'] = 'sel14--on' in r
        p['num'] = txt(re.search(r'<span class="mono13"[^>]*>(.*?)</span>', r, re.S).group(1))
        nat = txt(re.search(r'<span class="petit13">(.*?)</span>', r, re.S).group(1))
        p['note_nature'] = ''
        if ' · ' in nat:
            nat, p['note_nature'] = nat.split(' · ', 1)
        p['nature'] = nat
        p['code'] = txt(re.search(r'<span class="code13"[^>]*>(.*?)</span>', r, re.S).group(1))
        p['nom'] = txt(re.search(r'data-l="Nom sur la pièce"[^>]*><span><b[^>]*>(.*?)</b>', r, re.S).group(1))
        p['montant'] = txt(re.search(r'<span class="monnaie14">(.*?)</span>', r, re.S).group(1))
        pj = re.search(r'<span class="(pj14[^"]*)">(.*?)</span>', r, re.S)
        p['papier'] = txt(pj.group(2))
        suivi = re.search(r'<span class="suivi14">(.*?)</span></div>$', r.strip(), re.S) or re.search(r'data-l="Suivi"[^>]*>(.*)', r, re.S)
        sv = suivi.group(1)
        past = re.search(r'<span class="pastille [^"]*"><span class="pastille__point"></span>(.*?)</span>', sv, re.S)
        lab = txt(past.group(1))
        p['etat'] = {'À traiter': 'todo', 'Question': 'q', 'Traitée': 'ok'}[lab]
        extra = re.findall(r'<span class="petit13">(.*?)</span>', sv, re.S)
        p['extra'] = [txt(e) for e in extra]
        out.append(p)
    return out


def lire_table(region, codes):
    out = []
    for tr in re.findall(r'<tr>(.*?)</tr>', region.split('<tbody>')[1], re.S):
        td = re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)
        p = {'coche': False, 'num': txt(td[0]), 'nature': txt(td[1]), 'nom': txt(td[2]), 'montant': txt(td[3]), 'papier': txt(td[4]),
             'note_nature': ''}
        lab = txt(td[5])
        p['extra'] = []
        if lab.startswith('Question'):
            p['etat'] = 'q'
            if 'réponse reçue' in lab:
                p['extra'] = ['Réponse reçue le 02/12']
        else:
            p['etat'] = {'À traiter': 'todo', 'Traitée': 'ok'}[lab]
        p['code'] = codes[(p['num'], p['nature'])]
        out.append(p)
    return out


# ---------------------------------------------------------------- la carte
NOMS_ETAT = {'todo': 'À traiter', 'q': 'Question au client', 'ok': 'Traitée'}
CLASSE_CHIP = {'todo': 'warn', 'q': 'qp', 'ok': 'ok'}


def fibtn(lab, icone=None, gris=True, dis=False):
    return '<button type="button" class="fi-btn%s sm"%s>%s%s</button>' % (' gray' if gris else '', ' disabled' if dis else '', ico(icone, 20) if icone else '', lab)


def carte_piece(p, o):
    s = p['etat']
    ck = ''
    if o['cases']:
        ck = '<label class="cpt-ck"><input type="checkbox"%s aria-label="Sélectionner %s"></label>' % (' checked' if p['coche'] else '', html.escape(p['num']))
    icone = ICON_TYPE[p['nature']]
    ligne2 = '%s · %s · <span class="cpt-code">%s</span>' % (html.escape(o['etab']), html.escape(p['nom']), html.escape(p['code']))
    extra = ''
    if p['nature'] in ('Rachat', 'Paiement du rachat', 'Règlement du déposant'):
        if p['papier'] == 'Papier lu':
            extra += '<p class="cpt-pp ok">%sPapier lu</p>' % ico('check', 14)
        elif p['papier'] == 'Papier manquant':
            extra += '<p class="cpt-pp ko">%sPapier manquant</p>' % ico('warn', 14)
    for e in p['extra']:
        if e.startswith('Réponse reçue') or e.startswith('Question posée'):
            extra += '<p class="cpt-qq">%s%s</p>' % (ico('mail', 14), html.escape(e))
        elif e.startswith('Pièce nouvelle'):
            extra += '<p class="cpt-nv">%s%s%s</p>' % (ico('warn', 14), html.escape(e), html.escape(' · ' + p['note_nature']) if p['note_nature'] else '')
        elif e == 'Avant votre lien':
            extra += '<p class="cpt-avl">%s</p>' % html.escape(e)
        else:
            raise SystemExit('extra inconnu : ' + e)
    gestes = ''
    if o['gestes'] == 'cabinet':
        if s == 'ok':
            gestes = fibtn('Remettre à traiter') + fibtn('Question', 'mail')
        elif s == 'todo':
            gestes = fibtn('Traitée', 'check') + fibtn('Question', 'mail')
        else:
            gestes = fibtn('Traitée', 'check')
    elif o['gestes'] == 'question':
        gestes = fibtn('Question', 'mail')
    ac = '<span class="cpt-ac">%s</span>' % gestes if gestes else ''
    cls = 'cpt-it %s%s' % (s, '' if o['cases'] else ' lecture') + ('' if gestes else ' sans-gestes')
    return ('<li class="%s">%s<span class="cpt-ic">%s</span>'
            '<div class="cpt-tx2"><p class="t"><b>%s</b> <button type="button" class="cpt-num">%s</button></p><p class="s">%s</p>%s</div>'
            '<span class="cpt-m">%s<small>TTC</small></span><span class="cpt-st"><span class="chip %s s">%s</span></span>%s</li>') % (
        cls, ck, ico(icone, 18), html.escape(p['nature']), html.escape(p['num']), ligne2, extra, html.escape(p['montant']),
        CLASSE_CHIP[s], NOMS_ETAT[s], ac)


def plur(n, a, b):
    return '%d %s' % (n, a if n < 2 else b)


def construire(pieces, o):
    n = {'todo': 0, 'q': 0, 'ok': 0}
    for p in pieces:
        n[p['etat']] += 1
    tot = len(pieces)
    onglets = [('À traiter', n['todo'], False), ('Questions au client', n['q'], False), ('Traitées', n['ok'], False), ('Toutes', tot, True)]
    segs = ''.join('<button type="button"%s aria-pressed="%s">%s<span class="n">%d</span></button>' % (' class="on"' if on else '', 'true' if on else 'false', l, c) for l, c, on in onglets)
    types = ''.join('<button type="button" class="cpt-ty%s" aria-pressed="%s">%s</button>' % (' on' if on else '', 'true' if on else 'false', l) for l, on in
                    [('Toutes', True), ('Ventes', False), ('Achats', False), ('Avoirs', False), ('Encaissements', False), ('Journées de caisse', False)])
    titre = ('<div class="cpt-hd2"><h3>%sSuivi des pièces · %s</h3></div>' % (ico('check', 20), o['mois']))
    hd = '<div class="cpt-hd"><div class="cx-seg" role="group" aria-label="État">%s</div><div class="cpt-tys" role="group" aria-label="Type de pièce">%s</div></div>' % (segs, types)
    bulk = ''
    if o['bulk']:
        nsel = sum(1 for p in pieces if p['coche'])
        toutes = nsel == tot and tot > 0
        b = fibtn('Tout désélectionner' if toutes else 'Tout sélectionner')
        b += '<span>%s</span>' % (plur(nsel, 'pièce sélectionnée', 'pièces sélectionnées') if nsel else 'Aucune pièce sélectionnée')
        dis = nsel == 0
        if o['bulk'] == 'cabinet':
            b += fibtn('Marquer traitées', 'check', gris=False, dis=dis) + fibtn('Remettre à traiter', dis=dis) + fibtn('Poser une question', 'mail', dis=dis)
        else:
            b += fibtn('Poser une question', 'mail') + o['refus']
        bulk = '<div class="cpt-bulk">%s</div>' % b
    liste = ''
    if not pieces:
        liste = ('<p class="cpt-vide">%s<span class="vt"><b>Aucune pièce en %s</b><span>%s</span></span></p>' % (ico('inbox', 20), o['mois'], o['vide']))
    else:
        rangees = sorted(enumerate(pieces), key=lambda ip: (ip[1]['date'], -ip[0]), reverse=True)
        jour = None
        for _, p in rangees:
            if p['date'] != jour:
                if jour:
                    liste += '</ul>'
                jour = p['date']
                liste += '<h4 class="cpt-day">%s</h4><ul class="cpt-list">' % jour_long(p['date'])
            liste += carte_piece(p, o)
        liste += '</ul>'
    return '<section class="cpt-card">%s%s%s%s</section>' % (titre, hd, bulk, liste)


CSS = """<style id="suivi-w23">
.cpt-it .s{white-space:normal;overflow:visible;text-overflow:clip}
.cpt-code{font:500 12px var(--f-m,ui-monospace,monospace);color:var(--tx2);white-space:nowrap}
.cpt-pp{display:flex;align-items:center;gap:4px;margin:3px 0 0;font-size:13px;font-weight:500}
.cpt-pp .i{flex:none}
.cpt-pp.ok{color:var(--ok)}
.cpt-pp.ko{color:var(--bad)}
.cpt-nv{display:flex;align-items:flex-start;gap:4px;margin:3px 0 0;font-size:13px;color:var(--warn)}
.cpt-nv .i{flex:none;margin-top:2px}
.cpt-avl{margin:3px 0 0;font-size:13px;color:var(--tx2)}
.cpt-qq{color:var(--qp)}
.cpt-num{color:var(--m1-accent-texte)}
.cpt-ty.on{border-color:var(--m1-accent-trait);background:var(--m1-accent-fond);color:var(--m1-accent-texte)}
.cpt-it.lecture{grid-template-columns:auto minmax(0,1fr) auto auto}
.cpt-it.lecture.sans-gestes{grid-template-columns:auto minmax(0,1fr) auto auto}
.cpt-bulk .geste-refuse13{margin-left:0}
.cpt-vide .vt{display:grid;gap:2px;text-align:center}
.cpt-vide .vt b{font-weight:600;color:var(--tx2)}
@media (max-width:640px){
  .cpt-it.lecture{grid-template-columns:auto minmax(0,1fr)}
  .cpt-it.lecture .cpt-m,.cpt-it.lecture .cpt-st,.cpt-it.lecture .cpt-ac{grid-column:2}
}
</style>
"""

# ---------------------------------------------------------------- la bande
CORRIGE = ('<li><b>Corrigé le 20/12/2026</b> · disposition de l’écran d’origine reprise (onglets d’état avec leur nombre, puces de type, pièces en cartes rangées par jour, '
           '« Traitée » et « Question » sur chaque pièce, « Tout sélectionner ») avec tout ce que l’écran modernisé y avait ajouté (exercice et mois, code du journal, papier, '
           'réponse reçue, pièce nouvelle d’un mois déjà traité, gestes sur les pièces choisies) (cabinet-hors-des-etablissements.md l. 23).</li>')
CORRIGE_P7 = ('<li><b>Corrigé le 20/12/2026</b> · la liste du suivi derrière la fenêtre n’est pas dessinée sur cette image : la fenêtre ne change pas ; la liste du suivi suit désormais la disposition de l’écran d’origine, avec tout ce que l’écran modernisé y avait ajouté, comme sur R14.1-suivi-des-pieces (cabinet-hors-des-etablissements.md l. 23).</li>')
REMPLACEMENTS_BANDE = {
    'p1': [('la colonne « Papier » dit si', 'la mention « Papier lu » ou « Papier manquant » dit si')],
    'p4': [('Colonne « Journal » des trois pièces', 'Code du journal des trois pièces')],
}


def bande(s, cle):
    a = s.find('<aside class="annotation"')
    b = s.find('</aside>', a)
    assert a > 0 and s.count('<aside class="annotation"') == 1
    band = s[a:b]
    m = band.find('<ul class="annotation__liste">')
    assert m > 0
    m += len('<ul class="annotation__liste">')
    band = band[:m] + (CORRIGE_P7 if cle == 'p7' else CORRIGE) + band[m:]
    for old, new in REMPLACEMENTS_BANDE.get(cle, []):
        assert band.count(old) == 1, (cle, old)
        band = band.replace(old, new)
    return s[:a] + band + s[b:]


def region_remplacee(s, debut, fin_marque, nouveau):
    i = s.index(debut)
    j = s.index(fin_marque, i) + len(fin_marque)
    return s[:i] + nouveau + s[j:]


def main():
    codes1 = None
    cache = {}
    for ec, nom, cle in PAGES:
        s = open(W + 'avant/' + nom, encoding='utf-8').read()
        if cle == 'p7':
            out = bande(s, cle)
            open(EC + ec, 'w', encoding='utf-8').write(out)
            print(cle, 'bande seule')
            continue
        if cle in ('p1', 'p4', 'p6'):
            i = s.index('<div class="chips14">') if cle == 'p1' else s.rindex('<section class="carte">')
            j = s.index('</section>', i) + len('</section>')
            ancien = s[i:j]
            pieces = lire_tab13(ancien)
            D = {'p1': D0655, 'p4': D0427, 'p6': D0512}[cle]
            for p in pieces:
                p['date'] = D[(p['num'], p['nature'])]
            if cle == 'p1':
                codes1 = {(p['num'], p['nature']): p['code'] for p in pieces}
            o = {'cases': cle != 'p6', 'gestes': {'p1': 'cabinet', 'p4': 'question', 'p6': None}[cle], 'etab': ETAB[cle], 'mois': MOIS_PAGE[cle],
                 'bulk': {'p1': 'cabinet', 'p4': 'assistante', 'p6': None}[cle]}
            if cle == 'p4':
                o['refus'] = re.search(r'<span class="geste-refuse13">.*?</span>', ancien, re.S).group(0)
            if cle == 'p6':
                for p in pieces:
                    assert p['etat'] == 'ok' and 'Avant votre lien' in p['extra']
            if cle == 'p1' and 'p1_ok' not in cache:
                cache['p1_ok'] = 1
            # la ligne « Question » d'une pièce en question, page assistante : le geste « Question » reste
            carte = construire(pieces, o)
            s2 = s[:i] + carte + s[j:]
        elif cle == 'p5':
            i = s.rindex('<section class="carte">')
            j = s.index('</section>', i) + len('</section>')
            vide = re.search(r'<span>(Rien à traiter.*?)</span>', s[i:j], re.S).group(1)
            o = {'cases': False, 'gestes': None, 'etab': '', 'mois': MOIS_PAGE[cle], 'bulk': None, 'vide': vide}
            s2 = s[:i] + construire([], o) + s[j:]
            pieces = []
        else:  # p2, p3
            i = s.index('<section class="card">')
            j = s.index('</section>', i) + len('</section>')
            if codes1 is None:
                s1 = open(W + 'avant/R14.1-suivi-des-pieces.html', encoding='utf-8').read()
                a = s1.index('<div class="chips14">')
                codes1 = {(p['num'], p['nature']): p['code'] for p in lire_tab13(s1[a:s1.index('</section>', a)])}
            pieces = lire_table(s[i:j], codes1)
            for p in pieces:
                p['date'] = D0655[(p['num'], p['nature'])]
            o = {'cases': True, 'gestes': 'cabinet', 'etab': ETAB[cle], 'mois': MOIS_PAGE[cle], 'bulk': 'cabinet'}
            # la page n'avait aucune case cochée : les gestes du lot sont grisés (aucune pièce choisie)
            s2 = s[:i] + construire(pieces, o) + s[j:]
        # CSS après le dernier <style> de la page
        k = s2.index('</head>')
        s2 = s2[:k] + CSS + s2[k:]
        s2 = bande(s2, cle)
        open(EC + ec, 'w', encoding='utf-8').write(s2)
        print(cle, len(pieces), 'cartes', [p['num'] for p in pieces])
    json.dump({'ok': 1}, open(W + 'appliquer.fait', 'w'))


main()

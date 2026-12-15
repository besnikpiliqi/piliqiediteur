"""Contrôle « ordre » : une liste triée par date l'est vraiment ; dans une série, les numéros croissent avec les dates ; un ticket Z
porte le rang de sa journée.

Usage : python3 -I c-ordre.py [--commit 4f55a495] [--sortie resultats/<date>/ordre.json]

Erreurs :
 - liste : dans un tableau qui a une colonne de date, une ligne hors du sens de la liste (le sens est celui de la flèche de
   l'en-tête, sinon celui de la majorité des lignes voisines) ; un tableau trié sur une autre colonne (flèche ailleurs) est laissé ;
 - série (page) : sur une même page, deux numéros d'une série dont le plus petit a la date la plus récente ;
 - série (registre) : un numéro montré avec une date hors de l'intervalle que donnent ses voisins du registre
   (documents-de-vente.md l. 27 : série continue, dans l'ordre de l'émission) ;
 - ticket Z : numéro différent du rang de sa journée depuis le premier Z de l'établissement (données fixes l. 105 et l. 112 ;
   caisse-et-clotures.md l. 47 : un Z par jour du calendrier).
"""
import collections
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import docs

H_DATE_LISTE = re.compile(r'^(Date|Journée|Jour|Reçu le|Émise? le|Émis le|Créée? le|Validée? le|Instant|Date et heure|Horodatage|Date \(heure de Paris\)|Date facture|Date de la pièce)\b', re.I)
DT = re.compile(r'(?<![\d/])(\d{2})/(\d{2})/(\d{4})(?:\s*(?:à\s*)?(\d{2}):(\d{2}))?')


def instant(s):
    m = DT.search(c.ns(s))
    if not m:
        return None
    try:
        return datetime.datetime(int(m.group(3)), int(m.group(2)), int(m.group(1)), int(m.group(4) or 0), int(m.group(5) or 0))
    except ValueError:
        return None


def jour(s):
    try:
        d, m, a = s.split('/')
        return datetime.date(int(a), int(m), int(d))
    except Exception:
        return None


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    # 1. listes triées par date
    for p, v in V.items():
        for ti, t in enumerate(v.get('tableaux', [])):
            cols = [c.ns(x) for x in t['cols']]
            fleches = [(i, h) for i, h in enumerate(cols) if '↓' in h or '↑' in h]
            idate = next((i for i, h in enumerate(cols) if H_DATE_LISTE.match(h.replace('↓', '').replace('↑', '').strip())), None)
            if idate is None:
                continue
            if fleches and fleches[0][0] != idate:
                continue
            sens_impose = None
            if fleches:
                sens_impose = -1 if '↓' in fleches[0][1] else 1
            rangs = []
            for li, l in enumerate(t['lignes']):
                if idate < len(l['c']):
                    x = instant(l['c'][idate])
                    if x:
                        rangs.append((li, x, l['c'][idate], ' | '.join(l['c'])[:200]))
            if len(rangs) < 3:
                continue
            monte = sum(1 for a, b in zip(rangs, rangs[1:]) if b[1] > a[1])
            descend = sum(1 for a, b in zip(rangs, rangs[1:]) if b[1] < a[1])
            sens = sens_impose or (1 if monte > descend else -1)
            if not sens_impose:
                # sans flèche, une liste n'est « triée par date » que si 3 paires voisines sur 4 au moins le disent
                if max(monte, descend) < 0.75 * (monte + descend) or monte + descend < 3:
                    continue
                # liste triée par numéro : l'ordre des dates relève du contrôle des séries, pas de la liste
                nums = []
                for li, x, _, _ in rangs:
                    m = docs.NUM.search(' '.join(t['lignes'][li]['c']))
                    nums.append((m.group(1), m.group(2), int(m.group(4))) if m else None)
                if all(nums) and len({n[:2] for n in nums}) == 1:
                    ns_ = [n[2] for n in nums]
                    if all(a < b for a, b in zip(ns_, ns_[1:])) or all(a > b for a, b in zip(ns_, ns_[1:])):
                        continue
            for a, b in zip(rangs, rangs[1:]):
                if (sens == 1 and b[1] < a[1]) or (sens == -1 and b[1] > a[1]):
                    err.append(c.erreur(p, '%s puis %s (ligne %d : %s)' % (a[2], b[2], b[0] + 2, b[3]),
                                        'liste du %s : %s' % ('plus ancien au plus récent' if sens == 1 else 'plus récent au plus ancien',
                                                              'flèche de la colonne « %s »' % cols[idate] if sens_impose else 'sens de %d lignes sur %d' % (max(monte, descend), len(rangs) - 1)),
                                        'ecrans.md (une liste suit l’ordre qu’elle annonce) ; sens lu sur la page', genre='liste', ou='tableau %d' % (ti + 1)))
    # 2. séries : sur une page, puis contre le registre
    D = reg['documents']
    par_serie = collections.defaultdict(list)
    for num, d in D.items():
        m = docs.NUM.fullmatch(num)
        if m and d.get('date') and 'conflits' not in d and m.group(1) not in ('ACH', 'AVF'):
            par_serie['%s-%s-%s' % m.group(1, 2, 3)].append((int(m.group(4)), jour(d['date']), num, ', '.join(d['sources'])))
    for k in par_serie:
        par_serie[k].sort()
    vus = set()
    for p, v in V.items():
        obs = [o for o in docs.observations(p, v) if o.get('date') and not o.get('evenement')]
        ser = collections.defaultdict(dict)
        for o in obs:
            if o['prefixe'] in ('ACH', 'AVF'):
                continue  # factures d'achat : la date est celle du fournisseur, aucune règle de série (données fixes l. 126)
            ser['%s-%s-%s' % (o['prefixe'], o['code'], o['annee'])].setdefault(o['n'], o)
        for s, d in ser.items():
            ks = sorted(d)
            for a, b in zip(ks, ks[1:]):
                da, db = jour(d[a]['date']), jour(d[b]['date'])
                if da and db and db < da:
                    k = (p, d[a]['num'], d[b]['num'])
                    if k in vus:
                        continue
                    vus.add(k)
                    err.append(c.erreur(p, '%s du %s, puis %s du %s' % (d[a]['num'], d[a]['date'], d[b]['num'], d[b]['date']),
                                        'dans une série, un numéro plus grand n’a jamais une date plus ancienne',
                                        'documents-de-vente.md l. 27 (série continue, numéro pris à l’émission, l. 34)', genre='série (page)', numero=d[b]['num']))
            # contre le registre
            for n, o in d.items():
                dj = jour(o['date'])
                if not dj or s not in par_serie:
                    continue
                avant = [x for x in par_serie[s] if x[0] < n and x[1] and x[1] > dj]
                apres = [x for x in par_serie[s] if x[0] > n and x[1] and x[1] < dj]
                for x in (avant[-1:] + apres[:1]):
                    k = (p, o['num'], x[2])
                    if k in vus or D.get(o['num'], {}).get('date') not in (None, o['date']):
                        continue
                    vus.add(k)
                    err.append(c.erreur(p, '%s du %s' % (o['num'], o['date']), '%s est du %s au registre : %s ne peut pas être %s' % (
                        x[2], x[1].strftime('%d/%m/%Y'), o['num'], 'plus ancien' if x[0] < n else 'plus récent'), x[3], genre='série (registre)', numero=o['num']))
    # 3. tickets Z : rang de la journée
    for p, v in V.items():
        for o in docs.observations(p, v):
            if o['prefixe'] != 'Z' or not o.get('date') or o.get('evenement'):
                continue
            s = reg['series'].get('Z-%s-%s' % (o['code'], o['annee']))
            if not s or not s.get('premier_jour'):
                continue
            d0, dj = jour(s['premier_jour']), jour(o['date'])
            if not dj or dj.year != int(o['annee']):
                continue
            attendu = (dj - d0).days + 1
            if attendu != o['n'] and (p, o['num']) not in vus:
                vus.add((p, o['num']))
                err.append(c.erreur(p, '%s : %s' % (o['num'], o.get('date_texte', o['date'])),
                                    'le Z du %s est Z-%s-%s-%06d (premier Z le %s, un Z par jour)' % (o['date'], o['code'], o['annee'], attendu, s['premier_jour']),
                                    '%s ; caisse-et-clotures.md l. 47' % s['source'], genre='ticket Z', numero=o['num']))
    c.finir('ordre', err, notes, commit)


if __name__ == '__main__':
    main()

"""Contrôle « établissements » : un établissement nommé avec sa société est bien un établissement de cette société, et une page
de l'espace d'une société ne montre pas les établissements d'une autre société.

Usage : python3 -I c-etablissements.py [--commit 4f55a495] [--sortie resultats/<date>/etablissements.json] [--site-public]

Erreurs (genre) :
 - autre société : « <Société> · <établissement> » dont l'établissement est celui d'une autre société du registre (nom entier,
   ou début de nom, avant « · », qui n'appartient qu'à des établissements d'autres sociétés), par exemple « Mobile Express ·
   Fort-de-France · Centre » (FDF est de SAS Maison Ferrand, m01.js l. 102) ;
 - nom court ambigu : « <Société> · <début de nom> » quand ce début de nom (« Lyon », « Nantes », « Marigot ») est celui de
   plusieurs établissements du registre : le nom entier lève le doute (donnees-fixes-des-images.md l. 174) ;
 - code d'une autre société : « <SOCIÉTÉ> · <CODE> » (sélecteur) ou « <nom d'établissement> <CODE> » dont le code est celui d'un
   établissement d'une autre société ;
 - nom inconnu : « <début de nom> · <Suite> » dont le début est celui d'un établissement du registre et le nom entier celui
   d'aucun (« Fort-de-France · Centre », donnees-fixes-des-images.md l. 174), hors de la forme « <Société> · … », vue plus haut ;
 - page d'une autre société : sur une page de l'espace d'une entreprise (panneau d'un de ses établissements ou espace de la
   société), « <Autre société> · … » nomme un établissement d'une autre entreprise (CLAUDE.md, « Produit » : aucun écran du
   panneau d'un établissement ne laisse deviner d'autres sociétés ; isolation-et-lectures.md).
Les pages de l'espace du cabinet, de l'espace de l'éditeur et les pages sans locataire ne relèvent pas du dernier genre.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c  # noqa: E402

SRC_REG = 'm01.js l. 93 à l. 107 ; donnees-fixes-des-images.md l. 21 à l. 29, l. 35 et l. 174 (QM100)'
SRC_ISO = 'CLAUDE.md, « Produit » (aucun écran du panneau d’un établissement ne laisse deviner d’autres sociétés) ; isolation-et-lectures.md ; donnees-fixes-des-images.md l. 174 (QM100)'

# Établissement d'exemple écrit en prose dans les données fixes (pas dans le tableau des l. 21 à l. 29).
EN_PLUS = {'CRS': {'code': 'CRS', 'societe': '0641', 'nom': 'Créteil · Soleil', 'etat': 'fermé le 30/11/2027',
                   'sources': ['donnees-fixes-des-images.md l. 174 (QM100)']}}


def court(nom):
    return re.sub(r'^(SAS|SARL|EI|EURL|SA) ', '', nom or '').strip()


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    deja = set()

    def ajoute(p, ecran, attendu, source, genre):
        k = (p, genre, ecran[:120])
        if k not in deja:
            deja.add(k)
            err.append(c.erreur(p, ecran, attendu, source, genre=genre))

    ets = dict(reg['etablissements'])
    for k, e in EN_PLUS.items():
        ets.setdefault(k, e)
    # sociétés : clé → noms courts (« Mobile Express », « MOBILE EXPRESS »)
    noms_soc = {}
    for k, s in reg['societes'].items():
        ns = {court(s.get('nom')), court(s.get('raison_m01'))}
        noms_soc[k] = {n for n in ns if n and len(n) >= 6 and not re.match(r'^(DR|L\.)\b', n.upper())}
    soc_de_nom = {}
    for k, ns in noms_soc.items():
        for n in ns:
            soc_de_nom[n] = k
            soc_de_nom[n.upper()] = k
    # établissements : nom entier → société ; tête (avant « · ») → sociétés et établissements ; code → sociétés
    entier = {}
    tetes = collections.defaultdict(set)
    code_soc = collections.defaultdict(set)
    for k, e in ets.items():
        entier[e['nom']] = e['societe']
        entier[e['nom'].replace('’', "'")] = e['societe']
        t = e['nom'].split(' · ')[0]
        if ' · ' in e['nom']:
            tetes[t].add((k, e['societe']))
        code_soc[k.split('@')[0]].add(e['societe'])
    noms_ent = sorted(entier, key=len, reverse=True)
    socs_avec_ets = {e['societe'] for e in ets.values()}
    noms_tete = sorted(tetes, key=len, reverse=True)
    socs_courts = sorted({n for n in soc_de_nom if not n.isupper()}, key=len, reverse=True)
    socs_caps = sorted({n for n in soc_de_nom if n.isupper()}, key=len, reverse=True)
    # société d'une page : locataire (entreprise, ou établissement d'une entreprise)
    soc_tenant = {}
    for n, k in soc_de_nom.items():
        soc_tenant[n.upper()] = k
    for nom, k in entier.items():
        soc_tenant[nom.upper()] = k

    def societe_de_la_page(v):
        t = (v.get('tenant') or {}).get('nom') or ''
        esp = (v.get('espace') or '')
        if 'cabinet' in esp.lower() or 'éditeur' in esp.lower() or re.match(r'^Opérateur', t):
            return None
        k = soc_tenant.get(court(t).upper()) or soc_tenant.get(t.upper())
        if k in ('CAB',):
            return None
        return k

    RE_SOC = re.compile(r'(?<![\w’\'-])(' + '|'.join(re.escape(n) for n in socs_courts) + r') · ')
    tetes_seules = [n for n in noms_tete if n not in soc_de_nom]
    RE_TETE = re.compile(r'(?<![\w’\'-])(' + '|'.join(re.escape(n) for n in tetes_seules) + r') · ')
    RE_CAPS = re.compile(r'(?<![\w’\'-])(' + '|'.join(re.escape(n) for n in socs_caps) + r') · ([A-Z0-9]{3})(?![\w])')
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        sp = societe_de_la_page(v)
        for m in RE_SOC.finditer(t):
            k = soc_de_nom[m.group(1)]
            reste = t[m.end():m.end() + 80]
            ext = c.extrait(t, m.start(), m.end() + 40, 30)
            if sp and k != sp and reg['societes'].get(k, {}).get('type', 'entreprise') == 'entreprise':
                ajoute(p, ext, 'seulement les établissements de la société de la page (%s)' % reg['societes'].get(sp, {}).get('nom', sp),
                       SRC_ISO, 'page d’une autre société')
            # nom entier « Société · Établissement » ou « Société · Nom »
            plein = m.group(1) + ' · ' + reste
            if any(plein.startswith(n) for n in noms_ent if entier[n] == k):
                continue
            nom = next((n for n in noms_ent if reste.startswith(n) and not re.match(r'[\w]', reste[len(n):len(n) + 1] or ' ')), None)
            if nom:
                if entier[nom] != k:
                    ajoute(p, ext, '« %s » est un établissement de %s, pas de %s' % (nom, reg['societes'].get(entier[nom], {}).get('nom', entier[nom]),
                                                                                    reg['societes'].get(k, {}).get('nom', k)), SRC_REG, 'autre société')
                continue
            if k not in socs_avec_ets:
                continue  # société sans établissement au registre (EI Atelier Lemoine) : son nom d'établissement est le sien
            tete = next((n for n in noms_tete if reste.startswith(n) and not re.match(r'[\w’\'-]', reste[len(n):len(n) + 1] or ' ')), None)
            if not tete:
                continue
            a_elle = [x for x in tetes[tete] if x[1] == k]
            if not a_elle:
                ajoute(p, ext, '« %s » est le début du nom d’un établissement de %s, pas de %s' % (
                    tete, ', '.join(sorted({reg['societes'].get(x[1], {}).get('nom', x[1]) for x in tetes[tete]})),
                    reg['societes'].get(k, {}).get('nom', k)), SRC_REG, 'autre société')
            elif len(tetes[tete]) > 1:
                ajoute(p, ext, 'le nom entier de l’établissement (« %s » est le début du nom de %s)' % (
                    tete, ', '.join(sorted('« %s »' % ets[x[0]]['nom'] for x in tetes[tete]))), SRC_REG, 'nom court ambigu')
            # code juste après le nom court : « Lyon LYO »
            mc = re.match(re.escape(tete) + r' ([A-Z]{3})\b', reste)
            if mc and mc.group(1) in code_soc and k not in code_soc[mc.group(1)]:
                ajoute(p, ext, 'le code %s est celui d’un établissement de %s' % (mc.group(1), ', '.join(sorted(
                    reg['societes'].get(x, {}).get('nom', x) for x in code_soc[mc.group(1)]))), SRC_REG, 'code d’une autre société')
        # nom d'établissement que le registre ne connaît pas : « <début de nom> · <suite> » (« Fort-de-France · Centre »)
        for m in RE_TETE.finditer(t):
            av = t[max(0, m.start() - 40):m.start()]
            if re.search(r'(' + '|'.join(re.escape(n) for n in socs_courts) + r') · $', av):
                continue  # « Société · … » : vu plus haut
            if any(t.startswith(n, m.start()) for n in noms_ent):
                continue
            suite = t[m.end():m.end() + 30]
            if any(t.startswith(n, m.end()) for n in noms_ent) or any(t.startswith(n + ' · ', m.end()) for n in noms_tete):
                continue  # liste d'établissements séparés par « · » (« Paris 11e · Montreuil · Croix-de-Chavaux »)
            if not re.match(r'[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ’\'-]', suite):
                continue  # code, nombre, minuscule : pas un nom
            tete = m.group(1)
            ajoute(p, c.extrait(t, m.start(), m.end() + 20, 30), 'un établissement du registre (%s)' % ', '.join(sorted(
                '« %s »' % ets[x[0]]['nom'] for x in tetes[tete])), SRC_REG, 'nom inconnu')
        for m in RE_CAPS.finditer(t):
            k = soc_de_nom[m.group(1)]
            code = m.group(2)
            if code in code_soc and k not in code_soc[code]:
                ajoute(p, c.extrait(t, m.start(), m.end(), 30), 'le code %s est celui d’un établissement de %s' % (code, ', '.join(sorted(
                    reg['societes'].get(x, {}).get('nom', x) for x in code_soc[code]))), SRC_REG, 'code d’une autre société')
    notes.append('Établissements du registre : %d, plus %s (donnees-fixes-des-images.md l. 174).' % (len(reg['etablissements']), ', '.join(EN_PLUS)))
    c.finir('etablissements', err, notes, commit)


if __name__ == '__main__':
    main()

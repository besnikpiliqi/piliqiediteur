"""Contrôle « noms et identifiants » : une même société, un même établissement, un même client s'écrivent partout pareil ;
SIREN et SIRET passent la clé de Luhn ; un numéro de TVA a la bonne clé pour son SIREN ; IBAN et EAN ont leur clé.

Usage : python3 -I c-identifiants.py [--commit 4f55a495] [--sortie resultats/<date>/identifiants.json]

Erreurs (genre) :
 - clé SIREN / clé SIRET : numéro qui ne passe pas la clé de Luhn (catalogue.md l. 20 ; demonstration.md l. 33 et l. 35) ;
 - SIREN réel possible : SIREN qui ne commence pas par 00 (numeros-fictifs.json, « regle » : les SIREN commencent par 00, aucun
   n'existe au répertoire ; demonstration.md l. 34) ;
 - clé TVA : FR + clé + SIREN, clé différente de (12 + 3 × (SIREN mod 97)) mod 97 ;
 - clé IBAN : reste de la division par 97 différent de 1 (catalogue.md l. 101) ;
 - EAN : clé fausse, ou premier chiffre différent de 2 (demonstration.md l. 36) ;
 - SIRET du registre / SIREN du registre / TVA du registre : numéro écrit juste après le nom d'un établissement ou d'une société du
   registre, différent du sien (m01.js et numeros-fictifs.json) ;
 - graphie : nom d'une société, d'un établissement, d'un client ou d'un fournisseur du registre écrit autrement (accents, majuscules,
   séparateurs), hors des écritures toutes en capitales (raison sociale du répertoire, conflit C16) et des adresses e-mail ;
 - sélecteur : sélecteur d'établissement ou de société (menu) dont le nom, le code, la société ou le SIREN ne s'accordent pas avec
   le registre ;
 - sélecteur écriture / sélecteur avatar : un même sélecteur écrit de deux façons (SIREN groupé ou non ; lettres de l'avatar) : les
   pages hors de l'écriture la plus montrée (aucune règle ne dit les lettres de l'avatar : conflit du registre).
"""
import collections
import os
import re
import sys
import unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import commun as c  # noqa: E402

SRC_LUHN = 'catalogue.md l. 20 (clé de Luhn du SIREN, et du SIRET) ; demonstration.md l. 33 et l. 35 (chaque numéro avec sa clé juste)'
SRC_00 = 'numeros-fictifs.json, « regle » (les SIREN commencent par 00 et n’existent pas au répertoire) ; demonstration.md l. 34'
SRC_TVA = 'demonstration.md l. 33 et l. 35 (numéro de TVA avec sa clé juste : clé = (12 + 3 × (SIREN mod 97)) mod 97)'
SRC_IBAN = 'catalogue.md l. 101 (IBAN : reste de la division par 97 égal à 1) ; demonstration.md l. 35'
SRC_EAN = 'demonstration.md l. 36 (EAN à circulation restreinte, premier chiffre 2, avec sa clé)'


def plat(s):
    """Même longueur que s : sans accents, en capitales, apostrophe droite."""
    out = []
    for ch in s:
        x = unicodedata.normalize('NFD', ch)[0] if ch != 'ß' else ch
        out.append(x.upper() if len(x.upper()) == 1 else x)
    return ''.join(out).replace('’', "'")


def luhn(s):
    t = 0
    for i, ch in enumerate(reversed(s)):
        d = int(ch)
        if i % 2:
            d *= 2
            d = d - 9 if d > 9 else d
        t += d
    return t % 10 == 0


def siret_ok(s):
    return luhn(s) or (s.startswith('356000000') and sum(int(x) for x in s) % 5 == 0)


def cle_tva(siren):
    return (12 + 3 * (int(siren) % 97)) % 97


def iban_ok(s):
    s = s.replace(' ', '').upper()
    s = s[4:] + s[:4]
    return int(''.join(str(int(ch, 36)) for ch in s)) % 97 == 1


def ean_ok(s):
    d = [int(x) for x in s]
    return (10 - sum(x * (3 if i % 2 else 1) for i, x in enumerate(d[:12])) % 10) % 10 == d[12]


def grp(s):
    return ' '.join([s[0:3], s[3:6], s[6:9]] + ([s[9:]] if len(s) > 9 else []))


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    deja = set()

    def ajoute(p, ecran, attendu, source, genre, **x):
        k = (p, genre, ecran[:90])
        if k not in deja:
            deja.add(k)
            err.append(c.erreur(p, ecran, attendu, source, genre=genre, **x))

    socs = {}  # nom plat → (clé, siren, numéro de TVA)
    for k, s in reg['societes'].items():
        if s.get('siren'):
            for n in {s.get('raison_m01'), re.sub(r'^(SAS|SARL|EI) ', '', s.get('nom') or '')}:
                if n:
                    socs[plat(n)] = (k, s['siren'], s.get('numero_tva'))
    ets = {plat(e['nom']): (k, e['siret'], e['societe']) for k, e in reg['etablissements'].items() if e.get('siret')}
    ets_nom = {e['nom']: (k.split('@')[0], e['societe']) for k, e in reg['etablissements'].items()}
    raison = {k: s.get('raison_m01') for k, s in reg['societes'].items()}
    siren_de = {k: s.get('siren') for k, s in reg['societes'].items()}
    # noms à graphie suivie
    noms = set()
    for e in reg['etablissements'].values():
        noms.add(e['nom'])
    for s in reg['societes'].values():
        n = re.sub(r'^(SAS|SARL|EI) ', '', s.get('nom') or s.get('raison_m01') or '')
        if n:
            noms.add(n)
    for n in list(reg['clients']) + list(reg['fournisseurs']):
        noms.add(re.sub(r'^(SAS|SARL|EI) ', '', n))
    SEP = r"[\s·\-–—,']*"
    motifs = {}
    for n in noms:
        mots = re.findall(r"[^\s·\-–—,'’]+", plat(n))
        if len(mots) < 2 and len(n) < 8:
            continue
        motifs[n] = re.compile(r"(?<![\w.@/_-])" + SEP.join(re.escape(m) for m in mots) + r"(?![\w@/_]|\.\w|-\w)")

    sel = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        f = plat(t)
        # 1. SIREN, SIRET et leur registre
        for m in re.finditer(r'(?<![\d,.])(\d{3} \d{3} \d{3}|\d{9})(?:( \d{5})|(\d{5}))?(?![\d,])', t):
            if m.group(3) and ' ' in m.group(1) or m.group(2) and ' ' not in m.group(1):
                continue  # écriture qui n'est ni groupée ni d'un seul tenant : autre nombre (FEC, dates)
            av = t[max(0, m.start() - 40):m.start()]
            avp = f[max(0, m.start() - 90):m.start()]
            if re.search(r'[A-Z]{2}\s?\d{0,2}\s?$', av) and not re.search(r'SIRE[NT]\s*\*?\s*:?\s*$', av):
                continue  # numéro de TVA étranger ou FR (vu plus bas)
            num = m.group(1).replace(' ', '')
            ext = c.extrait(t, m.start(), m.end(), 50)
            if m.group(2) or m.group(3):
                siret = num + (m.group(2) or m.group(3)).strip()
                if not siret_ok(siret):
                    ajoute(p, ext, 'un SIRET dont la clé de Luhn est juste', SRC_LUHN, 'clé SIRET', numero=siret)
                if not num.startswith('00'):
                    ajoute(p, ext, 'un SIREN fictif, commençant par 00', SRC_00, 'SIREN réel possible', numero=num)
                best, pos = None, -1
                for n, x in ets.items():
                    i = avp.rfind(n)
                    if i > pos:
                        pos, best = i, (n, x)
                if best and siret != best[1][1]:
                    ajoute(p, ext, 'SIRET %s de %s' % (grp(best[1][1]), best[1][0]), 'registre.json, établissement %s (m01.js, numeros-fictifs.json)' % best[1][0],
                           'SIRET du registre', numero=siret)
                continue
            if not re.search(r'SIREN', av[-35:]):
                continue
            if not luhn(num):
                ajoute(p, ext, 'un SIREN dont la clé de Luhn est juste', SRC_LUHN, 'clé SIREN', numero=num)
            if not num.startswith('00'):
                ajoute(p, ext, 'un SIREN fictif, commençant par 00', SRC_00, 'SIREN réel possible', numero=num)
            best, pos = None, -1
            for n, x in socs.items():
                i = avp.rfind(n)
                if i > pos:
                    pos, best = i, (n, x)
            if best and num != best[1][1]:
                ajoute(p, ext, 'SIREN %s de la société %s' % (grp(best[1][1]), best[1][0]), 'registre.json, société %s (m01.js, numeros-fictifs.json)' % best[1][0],
                       'SIREN du registre', numero=num)
        # 2. TVA intracommunautaire française
        for m in re.finditer(r'(?<![A-Z\d])FR ?(\d{2}) ?(\d{3}) ?(\d{3}) ?(\d{3})(?!\d)', t):
            siren = m.group(2) + m.group(3) + m.group(4)
            ext = c.extrait(t, m.start(), m.end(), 50)
            if int(m.group(1)) != cle_tva(siren):
                ajoute(p, ext, 'FR%02d%s' % (cle_tva(siren), siren), SRC_TVA, 'clé TVA', numero=m.group(0))
            avp = f[max(0, m.start() - 90):m.start()]
            best, pos = None, -1
            for n, x in socs.items():
                i = avp.rfind(n)
                if i > pos:
                    pos, best = i, (n, x)
            if best and best[1][2] and siren != best[1][1]:
                ajoute(p, ext, '%s, numéro de TVA de la société %s' % (best[1][2], best[1][0]), 'registre.json, société %s' % best[1][0], 'TVA du registre', numero=m.group(0))
        # 3. IBAN
        for m in re.finditer(r'\b([A-Z]{2}\d{2}(?: ?[\dA-Z]{4}){3,7}(?: ?[\dA-Z]{1,3})?)\b', t):
            x = m.group(1)
            if not re.match(r'(FR|DE|BE|ES|IT|LU|MC|NL|PT|GB|CH|AT|IE)\d{2}', x) or len(x.replace(' ', '')) < 14:
                continue
            if not iban_ok(x):
                ajoute(p, c.extrait(t, m.start(), m.end(), 50), 'un IBAN dont la clé est juste', SRC_IBAN, 'clé IBAN', numero=x)
        # 4. EAN
        for m in re.finditer(r'(?<![\d,.])(\d{13})(?![\d,])', t):
            x = m.group(1)
            if not ean_ok(x) or x[0] != '2':
                ajoute(p, c.extrait(t, m.start(), m.end(), 40), 'un EAN de préfixe 20 à 29 avec sa clé', SRC_EAN, 'EAN', numero=x)
        # 5. graphie des noms
        for n, rx in motifs.items():
            for m in rx.finditer(f):
                o = t[m.start():m.end()]
                if o == n or o.replace('’', "'") == n.replace('’', "'") or o.upper() == o or (o[0].islower() and n[0].isupper()):
                    continue
                ajoute(p, c.extrait(t, m.start(), m.end(), 40), n, 'registre.json (nom du registre : données fixes, m01.js)', 'graphie', nom=n)
        # 6. sélecteur du menu
        tn = v.get('tenant') or {}
        nom, sous, tav = tn.get('nom'), tn.get('sous') or '', tn.get('tav')
        if not nom:
            continue
        if v.get('sp') == 'etab' and nom in ets_nom:
            code, soc = ets_nom[nom]
            attendu = '%s · %s' % (raison.get(soc) or '', code)
            ms = re.fullmatch(r'(.+) · ([A-Z0-9]{2,4})', sous)
            if ms and (ms.group(2) != code or plat(ms.group(1)) != plat(raison.get(soc) or '')):
                ajoute(p, 'sélecteur : %s / %s' % (nom, sous), attendu, 'registre.json, établissement %s' % code, 'sélecteur')
            sel[('établissement', nom)][(sous, tav)].add(p)
        elif v.get('sp') in ('soc', 'cab'):
            k = next((x for x, r_ in raison.items() if r_ and plat(r_) == plat(nom)), None)
            if k:
                ms = re.fullmatch(r'SIREN ([\d ]+)', sous)
                if ms and ms.group(1).replace(' ', '') != siren_de.get(k):
                    ajoute(p, 'sélecteur : %s / %s' % (nom, sous), 'SIREN %s' % grp(siren_de[k]), 'registre.json, société %s' % k, 'sélecteur')
                sel[('société', nom)][(sous, tav)].add(p)
    # écriture du sélecteur : celle que montrent le plus de pages (SIREN groupé ou non ; avatar, conflit du registre)
    selreg = reg.get('selecteurs', {})
    for (genre, nom), vals in sel.items():
        avs = collections.defaultdict(set)
        sous = collections.defaultdict(set)
        for (s1, t1), ps in vals.items():
            avs[t1] |= ps
            sous[s1] |= ps
        if len(avs) > 1 and not reg.get('avatars'):
            o = sorted(avs.items(), key=lambda kv: -len(kv[1]))
            if len(o[0][1]) == len(o[1][1]):
                notes.append('avatar du sélecteur %s : égalité entre %s' % (nom, ', '.join('%s (%d)' % (k, len(x)) for k, x in o)))
            else:
                idc = (selreg.get(nom) or {}).get('conflit')
                for a, ps in o[1:]:
                    for p in sorted(ps):
                        ajoute(p, 'sélecteur : %s / avatar %s' % (nom, a), 'avatar « %s », comme %d autres pages' % (o[0][0], len(o[0][1])),
                               ('conflit %s de conflits.md ; ' % idc if idc else '') + 'pages : %s' % ', '.join('%s (%d)' % (k, len(x)) for k, x in o),
                               'sélecteur avatar')
        if len(sous) > 1:
            o = sorted(sous.items(), key=lambda kv: -len(kv[1]))
            if len(o[0][1]) == len(o[1][1]):
                notes.append('sélecteur %s : égalité entre %s' % (nom, ', '.join('%s (%d)' % (k, len(x)) for k, x in o)))
                continue
            for s1, ps in o[1:]:
                for p in sorted(ps):
                    ajoute(p, 'sélecteur : %s / %s' % (nom, s1), '« %s », comme %d autres pages' % (o[0][0], len(o[0][1])),
                           'pages du sélecteur « %s » : %s' % (nom, ', '.join('%s (%d pages)' % (k, len(x)) for k, x in o)), 'sélecteur écriture')
    # lettres de l'avatar du sélecteur : règle des données fixes (l. 156, QM92), pour tout sélecteur d'une société, d'un cabinet ou
    # d'un établissement, qu'il soit ou non dans le registre
    AV = reg.get('avatars')
    if AV:
        code_de = {e.get('nom'): e.get('code') for k, e in reg['etablissements'].items() if e.get('nom')}

        def attendu_avatar(sp, nom):
            if sp == 'etab':
                code = code_de.get(nom)
                if code:
                    return code[:2].upper()
                for n2, a in AV['etablissements'].items():
                    if plat(n2) == plat(nom) or (n2.startswith('Marigot') and nom.startswith('Marigot')):
                        return a
                return None
            nu = re.sub(r'^(SAS|SARL|SA|EI|EURL|SASU|SCI)\s+', '', c.ns(nom).strip(), flags=re.I)
            lettres = re.sub(r'[^A-Za-zÀ-ÖØ-öø-ÿ]', '', nu)
            return lettres[:2].upper() if len(lettres) >= 2 else None
        inconnus = set()
        for p, v in V.items():
            tn = v.get('tenant') or {}
            nom, tav, sp = tn.get('nom'), tn.get('tav'), v.get('sp')
            if not nom or not tav or sp not in ('etab', 'soc', 'cab'):
                continue
            if re.match(r'^Opérateur [A-Z]$', c.ns(nom).strip()):
                continue  # espace de l'éditeur : initiales de l'opérateur (même ligne des données fixes), pas une société
            a = attendu_avatar(sp, nom)
            if a is None:
                inconnus.add('%s (%s)' % (nom, sp))
                continue
            if c.ns(tav).strip().upper() != a:
                ajoute(p, 'sélecteur : %s / avatar %s' % (nom, tav), 'avatar « %s » (%s)' % (a, AV['regle_etablissement'] if sp == 'etab' else AV['regle_societe']),
                       AV['source'] + ' (QM92)', 'sélecteur avatar')
        for nom, a in list(AV['societes'].items()):
            if attendu_avatar('soc', nom) != a:
                notes.append('ligne %s : « %s » donné « %s », la règle donne « %s »' % (AV['source'], nom, a, attendu_avatar('soc', nom)))
        if inconnus:
            notes.append('avatar : établissement sans code connu, non contrôlé : %s' % ', '.join(sorted(inconnus)))
    c.finir('identifiants', err, notes, commit)


if __name__ == '__main__':
    main()

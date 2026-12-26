"""Contrôle « personnes » : un même nom et les mêmes initiales partout ; le même rôle dans un même dossier ou une même société ;
les piles d'avatars d'un dossier montrent son équipe du registre.

Usage : python3 -I c-personnes.py [--commit 4f55a495] [--sortie resultats/<date>/personnes.json]

Erreurs :
 - graphie : un nom du registre écrit autrement (accent, point, espace : « Ines B. » pour « Inès B. ») ;
 - initiales : avatar dont les initiales ne sont pas celles du nom qu'il porte (titre, nom voisin, menu du compte) ;
 - rôle (en-tête) : le menu du compte donne à une personne du registre un rôle qu'elle n'a pas ; pour un compte que le registre n'a
   pas, le rôle qui diffère de celui de la majorité de ses pages (données fixes l. 51 : il garde ceux de ses images) ;
 - rôle (dossier) : dans un dossier, une personne montrée avec un rôle que l'équipe du registre ne lui donne pas
   (R13.4, données fixes l. 66), ou avec deux rôles parmi signataire, chef de mission, collaborateur, assistant, consultation
   (equipe-du-cabinet.md l. 25 : un seul par dossier) ;
 - pile : pile d'avatars d'un dossier qui ne montre pas son équipe du registre (personne en trop ou en moins).
 - rôle (dossier), carte « Votre équipe » ou « Votre équipe au cabinet » d'une page de société : chaque membre de la carte avec le rôle que l'équipe
   du dossier de cette société lui donne (le dossier se lit par la société de la page, comme pour le contrôle « dossiers »).
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import registre as R  # noqa: E402  (dossier d'une page de société, lu comme dans c-dossiers.py)

CARTE_EQUIPE = re.compile(r'(Votre équipe(?: au cabinet)?)\s+([A-ZÀ-Ý]{2,3}\s.{0,420}?)(?=Écrire un message|Paie confiée|Paie tenue|Seul le propriétaire|Prochaines échéances|$)')
ROLE_CARTE = [(r'(?:Expert-comptable\s+)?signataire\b', 'signataire'), (r'Chef(?:fe)? de mission\b', 'chef de mission'),
              (r'Collaborat(?:eur|rice) comptable\b', 'collaborateur comptable'), (r'Gestionnaire de (?:la )?paie\b', 'gestionnaire de paie'),
              (r'Juriste\b', 'juriste'), (r'Assistant(?:e)?\b', 'assistant')]

ROLES_DOSSIER = [
    (r'Signataire', 'signataire'), (r'Chef(?:fe)? de mission', 'chef de mission'), (r'Collaborat(?:eur|rice) comptable', 'collaborateur comptable'),
    (r'Assistant(?:e)?', 'assistant'), (r'Consultation', 'consultation'), (r'Gestionnaire de (?:la )?paie', 'gestionnaire de paie'), (r'Juriste', 'juriste'),
]
PRINCIPAUX = {'signataire', 'chef de mission', 'collaborateur comptable', 'assistant', 'consultation'}
MOTS_ROLE = [('propriétaire', r'propriétaire'), ('administrateur', r'administrat'), ('responsable', r'responsable'), ('vendeur', r'vendeu'),
             ('observateur', r'observat'), ('membre du cabinet', r'membre du cabinet'), ('expert-comptable', r'expert-comptable'), ('opérateur', r'opérateur')]


def mot_role(s):
    s = c.ns(s).lower()
    for k, rx in MOTS_ROLE:
        if re.search(rx, s):
            return k
    return None


def role_dossier(s):
    for rx, k in ROLES_DOSSIER:
        if re.fullmatch(r'\s*%s\s*' % rx, c.ns(s), re.I):
            return k
    return None


def lache(nom):
    """Expression qui trouve un nom écrit avec ou sans accents, points ou espaces."""
    out = ''
    for ch in nom:
        base = c.sans_accents(ch)
        if ch == '.':
            out += r'\.?'
        elif ch == ' ':
            out += r'\s*'
        elif base.isalpha():
            variantes = {ch, base, ch.upper(), base.upper(), ch.lower(), base.lower()}
            if base.lower() == 'e':
                variantes |= set('eéèêëEÉÈÊË')
            elif base.lower() == 'i':
                variantes |= set('iîïIÎÏ')
            elif base.lower() == 'a':
                variantes |= set('aàâAÀÂ')
            elif base.lower() == 'o':
                variantes |= set('oôöOÔÖ')
            elif base.lower() == 'u':
                variantes |= set('uùûüUÙÛÜ')
            elif base.lower() == 'c':
                variantes |= set('cçCÇ')
            out += '[' + ''.join(sorted(variantes)) + ']'
        else:
            out += re.escape(ch)
    return re.compile(r'(?<![A-Za-zÀ-ÿ.@/_-])' + out + r'(?![A-Za-zÀ-ÿ@_-])')


def main():
    commit, S, V, reg = c.charger()
    P = reg['personnes']
    D = reg['dossiers']
    err, notes = [], []
    noms = sorted(P, key=len, reverse=True)
    rx_noms = {n: lache(n) for n in noms if len(n) >= 5}
    ini = {n: P[n]['initiales'] for n in P}
    # équipes du registre : nom → rôles dans le dossier
    equipe = {}
    for code, d in D.items():
        r = collections.defaultdict(set)
        if d.get('signataire'):
            r[d['signataire']].add('signataire')
        if d.get('chef_de_mission'):
            r[d['chef_de_mission']].add('chef de mission')
        for a in d.get('autres_roles', []):
            k = role_dossier(a['role'])
            if k:
                r[a['nom']].add(k)
        equipe[code] = r
    src_eq = 'images-module-13/R13.4-equipes-des-dossiers.html (page de référence) ; données fixes l. 66, l. 81 et l. 123'
    noms_dossiers = {code: d['nom'] for code, d in D.items()}
    roles_inconnus = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, v in V.items():
        t = c.ns(v.get('ecran', ''))
        vus = set()
        # graphie
        for n, rx in rx_noms.items():
            for m in rx.finditer(t):
                x = m.group(0)
                if n.endswith('.') and not x.endswith('.') and t[m.end():m.end() + 1] == '.':
                    x += '.'
                if x == x.lower():
                    continue  # adresse, lien ou identifiant en minuscules : pas un nom affiché
                if c.ns(x) != n and x != n.upper() and (n, x) not in vus:
                    # « Paul R » suivi d'un autre mot en capitale n'est pas une graphie fautive (« Paul R. » attendu)
                    vus.add((n, x))
                    err.append(c.erreur(p, c.extrait(t, m.start(), m.end(), 40), n, ', '.join(P[n]['sources'][:2]), genre='graphie', personne=n))
        # initiales : menu du compte, avatars avec titre ou nom voisin
        k = v.get('compte') or {}
        if k.get('nom') and k.get('initiales'):
            attendu = ini.get(k['nom']) or c.ns(''.join(w[0] for w in re.findall(r"[A-Za-zÀ-ÿ]+", k['nom']) if w not in ('Dr',))[:1] + (re.findall(r"[A-Za-zÀ-ÿ]+", k['nom'])[-1][0] if len(re.findall(r"[A-Za-zÀ-ÿ]+", k['nom'])) > 1 else '')).upper()
            if c.sans_accents(k['initiales']) != c.sans_accents(attendu) and not k['nom'].startswith('Opérateur'):
                err.append(c.erreur(p, '%s · %s' % (k['initiales'], k['nom']), attendu, ', '.join(P.get(k['nom'], {}).get('sources', ['initiales du nom'])[:1]), genre='initiales', personne=k['nom']))
        for a in v.get('avatars', []):
            nom = None
            for n in noms:
                if a.get('titre', '').startswith(n) or a.get('voisin', '').startswith(n):
                    nom = n
                    break
            if nom and c.sans_accents(a['ini']) != c.sans_accents(ini[nom]) and (p, nom, a['ini']) not in vus:
                vus.add((p, nom, a['ini']))
                err.append(c.erreur(p, '%s · %s' % (a['ini'], (a.get('titre') or a.get('voisin'))[:60]), ini[nom], ', '.join(P[nom]['sources'][:1]), genre='initiales', personne=nom))
        # rôle du menu du compte
        if k.get('nom') and k.get('role'):
            mr = mot_role(k['role'])
            if k['nom'] in P and not P[k['nom']].get('hors_base') and mr and mr not in ('opérateur',):
                roles = [mot_role(r.get('role', '')) for r in P[k['nom']]['roles']]
                if mr not in roles:
                    err.append(c.erreur(p, '%s · %s' % (k['nom'], k['role']), ' ou '.join(sorted({r.get('role', '') for r in P[k['nom']]['roles']})),
                                        ', '.join(P[k['nom']]['sources'][:2]), genre='rôle (en-tête)', personne=k['nom']))
            elif mr:
                roles_inconnus[k['nom']][mr].add(p)
        # rôles dans un dossier : texte découpé par dossier (code suivi du nom)
        reperes = sorted((m.start(), code) for code, nom in noms_dossiers.items() for m in re.finditer(r'(?<!\d)%s(?!\d)' % code, t))
        page_dossier = None
        for h in v.get('h1', []) + [v.get('espace', '')]:
            for code, nom in noms_dossiers.items():
                if code in h or re.sub(r'^(SAS|SARL|EI) ', '', nom) in h:
                    page_dossier = code
        if page_dossier is None:
            codes = {code for _, code in reperes if re.search(r'(?<!\d)%s\s+%s' % (code, re.escape(noms_dossiers[code].split(',')[0][:12])), t)}
            if len(codes) == 1:
                page_dossier = codes.pop()
        if not reperes and page_dossier:
            reperes = [(0, page_dossier)]
        elif page_dossier and reperes and reperes[0][0] > 0:
            reperes = [(0, page_dossier)] + reperes
        for i, (deb, code) in enumerate(reperes):
            fin = reperes[i + 1][0] if i + 1 < len(reperes) else len(t)
            seg = t[deb:fin]
            vus_roles = collections.defaultdict(set)
            for n in noms:
                if n not in equipe.get(code, {}) and P.get(n, {}).get('roles', [{}])[0].get('societe') not in ('CAB', 'Cabinet Exemple'):
                    continue
                for rxr, kr in ROLES_DOSSIER:
                    for m in re.finditer(r'(?:%s\s*(?:·|:|,|\()\s*%s(?!\s*:)|%s\s*(?:·|:)\s*%s)(?![a-zà-ÿ])' % (re.escape(n), rxr, rxr, re.escape(n)), seg, re.I):
                        if re.search(r"(pas de|sans|n.a pas de)\s*$", seg[max(0, m.start() - 14):m.start()], re.I):
                            continue  # « n'a pas de chef de mission : Claire D., signataire » : le rôle est nié
                        vus_roles[n].add(kr)
                        if kr not in equipe.get(code, {}).get(n, set()) and (p, code, n, kr) not in vus:
                            vus.add((p, code, n, kr))
                            dans = sorted(equipe.get(code, {}).get(n, set()))
                            err.append(c.erreur(p, '%s (dossier %s)' % (c.extrait(seg, m.start(), m.end(), 30), code),
                                                '%s : %s dans le dossier %s' % (n, ', '.join(dans) if dans else 'aucun rôle', code), src_eq, genre='rôle (dossier)', personne=n, dossier=code))
            for n, rs in vus_roles.items():
                pr = rs & PRINCIPAUX
                if len(pr) > 1 and (p, code, n, 'deux') not in vus:
                    vus.add((p, code, n, 'deux'))
                    err.append(c.erreur(p, '%s : %s (dossier %s)' % (n, ', '.join(sorted(pr)), code), 'un seul rôle parmi signataire, chef de mission, collaborateur comptable, assistant, consultation',
                                        'equipe-du-cabinet.md l. 25', genre='rôle (dossier)', personne=n, dossier=code))
        # avatars dont le voisin est « Nom Rôle » : rôle dans le dossier de la page
        if page_dossier:
            for a in v.get('avatars', []):
                for n in equipe.get(page_dossier, {}).keys() | {x for x in P if P[x].get('roles', [{}])[0].get('societe') == 'CAB'}:
                    vz = c.ns(a.get('voisin', ''))
                    if vz.startswith(n + ' '):
                        kr = role_dossier(vz[len(n):])
                        if kr and kr not in equipe[page_dossier].get(n, set()) and (p, page_dossier, n, kr) not in vus:
                            vus.add((p, page_dossier, n, kr))
                            dans = sorted(equipe[page_dossier].get(n, set()))
                            err.append(c.erreur(p, '%s %s (dossier %s)' % (a['ini'], vz[:60], page_dossier),
                                                '%s : %s dans le dossier %s' % (n, ', '.join(dans) if dans else 'aucun rôle', page_dossier), src_eq,
                                                genre='rôle (dossier)', personne=n, dossier=page_dossier))
        # piles d'avatars d'un dossier
        for pl in v.get('piles', []):
            ctx = c.ns(pl['ctx'])
            m = re.match(r'^(\d{4}) ', ctx)
            code = m.group(1) if m else None
            if code is None and page_dossier and re.match(r'^Espace relié', ctx):
                code = page_dossier
            if code not in equipe or any(not re.fullmatch(r'[A-ZÀ-Ý]{2,3}', x) for x in pl['ini']):
                continue
            attendu = {ini[n] for n in equipe[code] if n in ini}
            montre = set(pl['ini'])
            if montre != attendu:
                err.append(c.erreur(p, '%s : %s' % (code, ' '.join(pl['ini'])), 'équipe du dossier %s : %s%s%s' % (
                    code, ' '.join(sorted(attendu)), (' ; manque ' + ' '.join(sorted(attendu - montre))) if attendu - montre else '',
                    (' ; en trop ' + ' '.join(sorted(montre - attendu))) if montre - attendu else ''), src_eq, genre='pile', dossier=code))
    # carte « Votre équipe au cabinet » d'une page de société : le rôle de chaque membre dans le dossier de la société
    for p, v in V.items():
        if v.get('sp') not in ('soc', 'etab'):
            continue
        t = c.ns(v.get('ecran', ''))
        m = CARTE_EQUIPE.search(t)
        if not m:
            continue
        code = R.dossier_de_la_page(v)
        if code not in equipe:
            continue
        titre, carte = m.group(1), m.group(2)
        membres = sorted((mm.start(), n) for n in equipe[code].keys() | {x for x in P if P[x].get('roles', [{}])[0].get('societe') in ('CAB', 'Cabinet Exemple')}
                         for mm in re.finditer(r'(?<![A-Za-zÀ-ÿ])%s\s' % re.escape(n), carte))
        for i, (deb, n) in enumerate(membres):
            fin = membres[i + 1][0] if i + 1 < len(membres) else len(carte)
            role_txt = carte[deb + len(n):fin].strip()
            role_txt = re.sub(r'\s+[A-ZÀ-Ý]{2,3}$', '', role_txt)  # initiales de l'avatar suivant
            for rxr, kr in ROLE_CARTE:
                if re.match(r'\s*%s' % rxr, role_txt, re.I):
                    if kr not in equipe[code].get(n, set()) and (p, code, n, kr) not in vus:
                        vus.add((p, code, n, kr))
                        dans = sorted(equipe[code].get(n, set()))
                        err.append(c.erreur(p, '%s %s (dossier %s, carte « %s »)' % (n, role_txt[:60], code, titre),
                                            '%s : %s dans le dossier %s' % (n, ', '.join(dans) if dans else 'aucun rôle', code), src_eq,
                                            genre='rôle (dossier)', personne=n, dossier=code))
                    break
    # comptes que le registre n'a pas : même rôle sur toutes leurs pages
    for n, rs in roles_inconnus.items():
        if len(rs) < 2:
            continue
        o = sorted(rs.items(), key=lambda kv: -len(kv[1]))
        for r, ps in o[1:]:
            for p in sorted(ps):
                err.append(c.erreur(p, '%s · %s' % (n, r), '%s, comme sur %d pages' % (o[0][0], len(o[0][1])), 'données fixes l. 51 (un compte hors du tableau garde le rôle de ses images)',
                                    genre='rôle (en-tête)', personne=n))
    c.finir('personnes', err, notes, commit)


if __name__ == '__main__':
    main()

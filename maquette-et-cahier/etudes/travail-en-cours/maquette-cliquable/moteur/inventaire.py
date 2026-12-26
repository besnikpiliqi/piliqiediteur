"""Inventaire d'une partie de la maquette : pages courantes, éléments cliquables, décisions mécaniques.

Usage :  python3 -I inventaire.py <NN>
Écrit :  parties/NN/inventaire.json   (chaque élément : décidé avec son numéro de règle, ou « à décider »)
         parties/NN/a-decider.md      (les éléments à décider, regroupés : une ligne par geste répété)
Lit :    la maquette (lecture seule) et, si elle existe, parties/_global.json (index_global.py)
"""
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import *  # noqa: E402,F403

MOTS_VIDES = set('les des une aux avec dans pour sur par que qui est pas son ses cette vos votre notre leur plus tout tous '
                 'page écran fiche liste fenêtre ouvrir voir lire afficher'.split())

ENTETE = {
    'recherche': ['palette'],
    'notifications': ['carte de notification', 'cloche ouverte', 'carte de la cloche'],
    'compte': ['menu du compte'],
}
ENTETE_PREF = {'recherche': ['ouverte'], 'notifications': ['une carte'], 'compte': ['ouvert']}
MOT_ESPACE = {'etab': 'établissement', 'soc': 'société', 'cab': 'cabinet'}


def route_norm(r):
    if not r:
        return None
    try:
        o = json.loads(r)
    except ValueError:
        return r
    return json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(',', ':'))


def route_projection(r):
    """(v, t) seulement : l'écran sans l'objet précis (x, doc, id…)."""
    if not r:
        return None
    try:
        o = json.loads(r)
    except ValueError:
        return None
    return '%s|%s' % (o.get('v'), o.get('t'))


def mots_signifiants(texte):
    return {m for m in mots(texte) if len(m) >= 4 and m not in MOTS_VIDES and not m.isdigit()}


def type_entete(d):
    c = d['classes']
    if 'ham' in c or d['data_a'] == 'nav' or d['aria'].lower().startswith('ouvrir le menu'):
        return 'ham'
    if 'srch' in c or d['data_a'] == 'palette':
        return 'recherche'
    if 'bell' in c or d['data_a'] == 'notifs' or d['aria'].lower() == 'notifications':
        return 'notifications'
    if 'who' in c or d['data_a'] == 'umenu' or d['aria'].lower().startswith('menu du compte'):
        return 'compte'
    return None


class Partie:
    def __init__(self, nn):
        self.nn = nn
        self.groupes, self.pages_gal = galerie(nn)
        self.src, self.manque = sources(nn, self.pages_gal)
        self.retirees = pages_retirees(nn, self.pages_gal)
        self.courantes = [p['page'] for p in self.pages_gal if p['page'] in self.src]
        self.meta = {p['page']: p for p in self.pages_gal}
        self.D = {}
        glob = lire_json(os.path.join(PARTIES, '_global.json'))
        self.glob = glob
        self.glob_ok = glob is not None
        self.glob_route = {}
        self.glob_proj = {}
        self.glob_label = {}
        self.glob_choix = {}
        for k, v in (glob or {}).items():
            if v['partie'] == nn:
                continue
            for r in v['routes_actives']:
                self.glob_route.setdefault(route_norm(r), []).append(k)
                self.glob_proj.setdefault(route_projection(r), []).append(k)
            for lab in v['menu_actif']:
                self.glob_label.setdefault((v['sp'], cle_label(lab)), []).append(k)
            for labels, actif in v.get('choix', []):
                self.glob_choix.setdefault((tuple(labels), cle_label(actif)), []).append(k)

    # ---------------------------------------------------------------- passe 1
    def lire_pages(self):
        for n in self.courantes:
            soup = BeautifulSoup(corps_seul(lire_fichier(self.src[n][1])), 'html.parser')
            el = extraire(soup)
            inf = info_page(soup, el)
            fond = texte_du_fond(soup)
            inf['routes_norm'] = {route_norm(r) for r in inf['routes_actives']}
            inf['routes_proj'] = {route_projection(r) for r in inf['routes_actives']}
            inf['labels_menu'] = {cle_label(x) for x in inf['menu_actif']}
            self.D[n] = {'elements': el, 'info': inf, 'fond': fond, 'emp': empreinte(fond)}

    def code(self, n):
        g = self.meta[n]['groupe']
        fc = code_de_page(n)
        # un écran que la galerie ne présente sous aucun titre à lui (ex. N23.7) garde le code de son nom de fichier
        # plutôt que de passer pour un état de l'écran précédent
        if (g is not None and g < len(self.groupes) and self.groupes[g]['code'] != fc
                and fc not in {x['code'] for x in self.groupes} and re.match(r'^[A-Za-z]+\d+\.\d+$', fc)):
            return fc
        if g is not None and g < len(self.groupes):
            return self.groupes[g]['code']
        return fc

    # ---------------------------------------------------------------- utilitaires de règles
    def suggerer_titres(self, n, d, max_=3):
        mt = mots_signifiants(d['libelle'] + ' ' + d['aria'])
        if not mt:
            return []
        sc = []
        for q in self.courantes:
            if q == n:
                continue
            m = self.meta[q]
            tt = mots_signifiants(m['titre'] + ' ' + m['desc'])
            c = len(mt & tt)
            if c:
                sc.append((c / len(mt), q))
        sc.sort(key=lambda x: (-x[0], x[1]))
        return [{'page': q, 'score': round(s, 2), 'titre': self.meta[q]['titre'][:90]} for s, q in sc[:max_]]

    def candidats_fond(self, n, max_=4):
        P = self.D[n]
        res = []
        for q in self.courantes:
            if q == n:
                continue
            Q = self.D[q]
            if Q['info']['a_fenetre']:
                continue
            exact = (Q['fond'] == P['fond'])
            s = 1.0 if exact else jaccard(P['emp'], Q['emp'])
            res.append((s, exact, q))
        res.sort(key=lambda x: (-x[0], x[2]))
        return res[:max_]

    def chercher_global_titre(self, mots_cles, sp=None):
        res = []
        for k, v in (self.glob or {}).items():
            if v['partie'] == self.nn:
                continue
            t = v['titre'].lower()
            if any(m in t for m in mots_cles):
                res.append(k)
        return res

    def meilleur_global(self, cles, info, pref=()):
        """Choisit parmi des pages d'autres parties : même compte, même espace, pas de fenêtre ouverte, mots préférés, puis ordre."""
        def rang(k):
            v = self.glob[k]
            t = v['titre'].lower()
            return (0 if meme_compte(v['compte'], info['compte']) else 1, 0 if v['sp'] == info['sp'] else 1,
                    1 if v['a_fenetre'] else 0, 0 if any(m in t for m in pref) else 1, k)
        return sorted(set(cles), key=rang)

    # ---------------------------------------------------------------- décisions
    def decide(self, n, d):
        """Retourne un dict de décision pour l'élément d de la page n."""
        D = self.D[n]
        info = D['info']
        z = d['zone']
        lab = d['libelle']
        lk = cle_label(lab) or cle_label(d['aria'])

        def ok(action, regle, motif, **kw):
            r = {'etat': 'decide', 'action': action, 'regle': regle, 'motif': motif, 'source': 'mecanique'}
            r.update(kw)
            return r

        def reste(motif, **kw):
            r = {'etat': 'a_decider', 'action': None, 'regle': None, 'motif': motif, 'source': 'mecanique'}
            r.update(kw)
            return r

        if z == 'note':
            return ok('note', None, 'bande « Annotation de maquette » : repliée dans « Notes du dessin »')
        # règle 6
        if d['desactive']:
            return ok('sans_effet', 6, 'désactivé dans le dessin : sans effet')

        # règle 2 / 3 : href existant
        if d['href'] is not None and d['balise'] == 'a':
            h = resoudre_href(d['href'], self.nn, set(self.courantes))
            if h[0] == 'page':
                return ok('page', 2, 'href existant vers une page de la partie', cible=h[1])
            if h[0] == 'retiree':
                return ok('a_dessiner', 1, 'href vers une page retirée de la galerie : plus dessinée',
                          ecran='Écran de la page retirée « %s »' % h[1])
            if h[0] == 'autre-partie':
                return ok('hors', 3, 'href vers une page d\'une autre partie', cible_hors=h[1])
            if h[0] == 'ancre':
                return ok('affichage', 5, 'ancre dans la page')
            if h[0] == 'externe':
                return ok('hors', 3, 'adresse extérieure : jamais suivie', cible_hors=None)

        # coque : en-tête
        if z == 'entete':
            t = type_entete(d)
            if t == 'ham':
                return ok('affichage', 5, 'menu burger : ouvre et ferme le menu de la page')
            if t:
                kw = ENTETE[t]
                # la page montre déjà ce résultat (palette, cloche ou menu du compte ouverts) : le geste reste sur la page
                if any(m in self.meta[n]['titre'].lower() for m in kw):
                    return ok('affichage', 5, 'en-tête « %s » : le résultat est déjà ouvert sur cette page' % t)
                # page de la partie qui montre ce résultat pour le même compte (règle 7 : jamais le menu, la palette ou la
                # carte d'un autre compte)
                loc = [q for q in self.courantes if q != n and any(m in self.meta[q]['titre'].lower() for m in kw)
                       and meme_compte(self.D[q]['info']['compte'], info['compte'])]
                if len(loc) == 1:
                    return ok('page', 7, 'en-tête « %s » : la page de la partie qui montre ce résultat' % t, cible=loc[0])
                if len(loc) > 1:
                    return reste('en-tête « %s » : plusieurs pages de la partie montrent ce résultat' % t,
                                 suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in loc[:5]])
                if not self.glob_ok:
                    return reste('en-tête « %s » : index global absent (lancer index_global.py)' % t)
                pref = list(ENTETE_PREF[t]) + [MOT_ESPACE.get(info['sp'], '@')]
                g = self.meilleur_global(self.chercher_global_titre(kw), info, pref)
                if g:
                    return ok('hors', 3, 'en-tête « %s » : dessiné dans une autre partie' % t, cible_hors=g[0], candidats_hors=g[1:6])
                return ok('a_dessiner', 3, 'en-tête « %s » : aucune page dessinée ne le montre' % t,
                          ecran='Résultat du geste d\'en-tête « %s »' % t)
            return reste('élément d\'en-tête inconnu', suggestions=self.suggerer_titres(n, d))

        # menu latéral : règle 7
        if z == 'menu':
            if d['actif']:
                return ok('affichage', 5, 'entrée de menu déjà active : on est sur cet écran')
            return self.decide_menu(n, d, ok, reste)

        # contenu et fenêtres
        a = d['data_a']
        if a in DATA_A_AFFICHAGE:
            return ok('affichage', 5, 'geste d\'affichage (%s)' % a)
        if d['balise'] == 'summary':
            return ok('affichage', 5, 'déplier / replier un bloc')
        if d['role'] == 'switch':
            return ok('affichage', 5, 'interrupteur : change l\'affichage')
        # onglets, filtres, segments
        if 'groupe_choix' in d:
            if d['actif']:
                return ok('affichage', 5, 'onglet ou filtre courant')
            lg = d['groupe_choix']
            cand = []
            for q in self.courantes:
                if q == n:
                    continue
                Qi = self.D[q]['info']
                if Qi['sp'] != info['sp'] or not meme_compte(Qi['compte'], info['compte']):
                    continue
                for e in self.D[q]['elements']:
                    if e['zone'] in ('menu', 'note'):
                        continue
                    if e.get('groupe_choix') == lg and e['actif'] and cle_label(e['libelle']) == lk:
                        cand.append(q)
                        break
            if len(cand) > 1:
                m = [q for q in cand if self.code(q) == self.code(n)]
                if len(m) >= 1:
                    cand = m
            if len(cand) == 1:
                return ok('page', 2, 'onglet ou filtre : la page où il est le choix courant', cible=cand[0])
            if not cand:
                g = self.meilleur_global(self.glob_choix.get((lg, lk), []), info)
                if g:
                    return ok('hors', 3, 'onglet ou filtre dont l\'état est dessiné dans une autre partie', cible_hors=g[0], candidats_hors=g[1:6])
                return ok('affichage', 5, 'onglet ou filtre dont aucune page ne montre l\'état : change l\'affichage de la page')
            return reste('onglet ou filtre : plusieurs pages le montrent courant',
                         suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in cand[:6]])
        # fermer / annuler d'une fenêtre : la page sous la fenêtre (règle 4)
        if d['fenetre'] and LABELS_FERMER.match(lk or lab.lower()):
            cf = self.candidats_fond(n)
            sug = [{'page': q, 'score': round(s, 3), 'identique': e, 'titre': self.meta[q]['titre'][:90]} for s, e, q in cf[:3]]
            exacts = [q for s, e, q in cf if e]
            if len(exacts) > 1:
                m = [q for q in exacts if self.code(q) == self.code(n)]
                exacts = m if m else exacts
            if len(exacts) == 1:
                return ok('page', 4, 'fermer la fenêtre : la même page sans la fenêtre (fond identique)', cible=exacts[0], au_plus_proche=False)
            prop = None
            if cf and cf[0][0] >= 0.80 and (len(cf) < 2 or cf[0][0] - cf[1][0] >= 0.02):
                prop = {'page': cf[0][2], 'score': round(cf[0][0], 3)}
            return reste('fermer la fenêtre : aucun fond identique unique, voir les pages proches', suggestions=sug, regle_prevue=4,
                         proposition=prop)
        if LABELS_RETOUR.match(lab.lower()) or LABELS_FERMER.match(lk or lab.lower()):
            sug = self.suggerer_titres(n, d)
            return reste('retour / annuler hors fenêtre : page d\'où l\'on vient', suggestions=sug, regle_prevue=4)
        # route d'écran de l'application (data-r)
        if d['data_r']:
            rn = route_norm(d['data_r'])
            loc = [q for q in self.courantes if q != n and rn in self.D[q]['info']['routes_norm']]
            if len(loc) == 1:
                return ok('page', 2, 'route d\'écran : la page de la partie qui est cet écran', cible=loc[0])
            if len(loc) > 1:
                return reste('route d\'écran : plusieurs pages de la partie', suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in loc[:6]])
            if self.glob_ok:
                g = self.meilleur_global(self.glob_route.get(rn, []), info)
                if g:
                    return ok('hors', 3, 'route d\'écran dessinée dans une autre partie', cible_hors=g[0], candidats_hors=g[1:6], route=d['data_r'])
                gp = self.meilleur_global(self.glob_proj.get(route_projection(d['data_r']), []), info)
                sug = [{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in self.courantes
                       if q != n and route_projection(d['data_r']) in self.D[q]['info']['routes_proj']][:3]
                return reste('route d\'écran sans page exacte (objet précis ou état non dessiné)',
                             route=d['data_r'], suggestions=sug, candidats_hors=gp[:4])
            return reste('route d\'écran : index global absent', route=d['data_r'])
        if LABELS_AFFICHAGE.match(lab.strip()) and not d['fenetre'] and not d['data_a']:
            return ok('affichage', 5, 'libellé de geste d\'affichage (pagination, tri, afficher…)')
        return reste('résultat à nommer', suggestions=self.suggerer_titres(n, d))

    def decide_menu(self, n, d, ok, reste):
        info = self.D[n]['info']
        lk = cle_label(d['libelle'])
        r = route_norm(d['data_r'])
        mem = []
        autres = []
        for q in self.courantes:
            if q == n:
                continue
            Qi = self.D[q]['info']
            if r and Qi['routes_norm']:
                hit = r in Qi['routes_norm']
            else:
                hit = lk in Qi['labels_menu']
            if not hit or Qi['a_fenetre']:
                continue
            if Qi['sp'] == info['sp'] and meme_compte(Qi['compte'], info['compte']):
                mem.append(q)
            elif Qi['sp'] == info['sp']:
                autres.append(q)
        if len(mem) == 1:
            return ok('page', 7, 'menu : la page de la partie que cette entrée ouvre pour le même compte', cible=mem[0])
        if len(mem) > 1:
            return reste('menu : plusieurs pages de la partie pour ce compte (états)',
                         suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in mem[:8]], regle_prevue=7)
        if autres:
            return reste('menu : aucune page de ce compte, mais d\'autres comptes ont cet écran dans la partie',
                         suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in autres[:8]], regle_prevue=7)
        # l'entrée change d'espace (ex. « La société » depuis un établissement) : sa route n'est jamais la route
        # active de la page qu'elle ouvre ; on propose les pages du même compte, d'un autre espace, sans fenêtre
        ailleurs = [q for q in self.courantes if q != n and meme_compte(self.D[q]['info']['compte'], info['compte'])
                    and self.D[q]['info']['sp'] != info['sp'] and not self.D[q]['info']['a_fenetre']]
        mots = [m[:6] for m in lk.split() if len(m) > 3]

        def score(q):
            t = cle_label(self.meta[q]['titre'] + ' ' + ' '.join(self.D[q]['info']['menu_actif']))
            return sum(m in t for m in mots)
        ailleurs = [q for q in ailleurs if score(q) > 0]
        ailleurs.sort(key=lambda q: -score(q))
        if ailleurs:
            return reste('menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d\'un autre espace (société, cabinet…) qui portent ce mot : l\'entrée change peut-être d\'espace',
                         suggestions=[{'page': q, 'titre': self.meta[q]['titre'][:90]} for q in ailleurs[:8]], regle_prevue=7)
        if not self.glob_ok:
            return reste('menu : index global absent (lancer index_global.py)')
        cles = list(self.glob_route.get(r, [])) if r else []
        if not cles:
            cles = [k for k in self.glob_label.get((info['sp'], lk), [])]
        g = self.meilleur_global(cles, info)
        if g:
            return ok('hors', 3, 'menu : écran dessiné dans une autre partie', cible_hors=g[0], candidats_hors=g[1:6])
        if not r:
            return reste('menu : aucune page ne porte ce libellé comme entrée active (écran peut-être dessiné sous un autre nom)',
                         regle_prevue=7)
        return ok('a_dessiner', 3, 'menu : aucune page dessinée ne montre cet écran (route sans page)',
                  ecran='Écran « %s » du menu (%s)' % (d['libelle'], info['compte'][:50] or 'compte inconnu'))

    # ---------------------------------------------------------------- clé de regroupement
    def cle(self, n, d):
        z = d['zone']
        lk = cle_label(d['libelle']) or cle_label(d['aria'])
        if z == 'menu':
            return 'menu|%s|%s' % (self.D[n]['info']['compte'][:60], lk)
        return '%s|%s|%s' % (z, lk, d['data_a'] or '')


def main():
    if len(sys.argv) != 2 or not nom_partie_ok(sys.argv[1]):
        raise SystemExit('usage : python3 -I inventaire.py <NN>')
    nn = sys.argv[1]
    t0 = time.time()
    P = Partie(nn)
    if not P.glob_ok:
        print('AVERTISSEMENT : parties/_global.json absent : les règles 3 (autres parties) resteront « à décider ». Lancer index_global.py.')
    P.lire_pages()
    out_pages = []
    comptes = {}
    a_decider = {}
    for n in P.courantes:
        D = P.D[n]
        els = []
        for d in D['elements']:
            dec = P.decide(n, d)
            cle = P.cle(n, d)
            e = {
                'i': d['index'], 'zone': d['zone'], 'balise': d['balise'], 'libelle': d['libelle'],
                'data_a': d['data_a'], 'data_r': d['data_r'], 'href': d['href'],
                'classes': d['classes'][:3], 'cle': cle, 'decision': dec,
            }
            els.append(e)
            k = dec['etat'] if dec['etat'] == 'a_decider' else 'decide'
            comptes[(d['zone'], k)] = comptes.get((d['zone'], k), 0) + 1
            if dec['etat'] == 'a_decider':
                a_decider.setdefault(cle, []).append((n, d['index'], d['libelle'], dec))
        meta = P.meta[n]
        out_pages.append({
            'page': n, 'titre': meta['titre'], 'desc': meta['desc'], 'etiquette': meta['etiquette'],
            'ecran': P.code(n), 'origine': P.src[n][0], 'sp': D['info']['sp'], 'compte': D['info']['compte'],
            'menu_actif': D['info']['menu_actif'], 'a_fenetre': D['info']['a_fenetre'],
            'elements': els,
        })
    n_el = sum(len(p['elements']) for p in out_pages)
    n_note = sum(1 for p in out_pages for e in p['elements'] if e['zone'] == 'note')
    n_dec = sum(1 for p in out_pages for e in p['elements'] if e['decision']['etat'] == 'decide' and e['zone'] != 'note')
    n_ad = sum(1 for p in out_pages for e in p['elements'] if e['decision']['etat'] == 'a_decider')
    par_regle = {}
    for p in out_pages:
        for e in p['elements']:
            dd = e['decision']
            if dd['etat'] == 'decide' and e['zone'] != 'note':
                par_regle[str(dd['regle'])] = par_regle.get(str(dd['regle']), 0) + 1
    resume = {
        'pages': len(out_pages), 'retirees': len(P.retirees), 'elements': n_el, 'notes_ignorees': n_note,
        'elements_a_traiter': n_el - n_note, 'decides': n_dec, 'a_decider': n_ad,
        'groupes_a_decider': len(a_decider), 'par_regle': par_regle,
        'par_zone': {'%s/%s' % k: v for k, v in sorted(comptes.items())},
        'index_global': P.glob_ok,
    }
    inv = {
        'partie': nn, 'resume': resume,
        'pages_retirees': P.retirees, 'pages_manquantes': P.manque,
        'groupes': P.groupes, 'pages': out_pages,
    }
    sortie = dossier_sortie(nn)
    ecrire_json(os.path.join(sortie, 'inventaire.json'), inv)
    # a-decider.md
    L = ['# Éléments à décider · partie %s' % nn, '',
         '%d éléments à décider en %d gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).' % (n_ad, len(a_decider)),
         'Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d\'élément (`elements`) règle un seul élément.', '']
    for cle, lst in sorted(a_decider.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        n0, i0, lab0, dec0 = lst[0]
        L.append('## `%s` · %d élément(s) · %d page(s)' % (cle, len(lst), len({x[0] for x in lst})))
        L.append('- motif : %s' % dec0['motif'])
        L.append('- premier : `%s` #%d « %s »' % (n0, i0, lab0))
        sg = dec0.get('suggestions') or []
        for s in sg[:3]:
            L.append('  - suggestion : `%s`%s · %s' % (s['page'], (' (%s)' % s['score']) if 'score' in s else '', s.get('titre', '')))
        if dec0.get('candidats_hors'):
            L.append('  - ailleurs : %s' % ', '.join(dec0['candidats_hors'][:3]))
        L.append('')
    with open(os.path.join(sortie, 'a-decider.md'), 'w', encoding='utf8') as f:
        f.write('\n'.join(L))
    print('partie %s : %d pages (%d retirées écartées), %d éléments dont %d notes ignorées' % (nn, len(out_pages), len(P.retirees), n_el, n_note))
    print('  décidés mécaniquement : %d (%.0f %%) ; à décider : %d (%.0f %%) en %d gestes distincts' % (
        n_dec, 100.0 * n_dec / max(1, n_el - n_note), n_ad, 100.0 * n_ad / max(1, n_el - n_note), len(a_decider)))
    print('  par règle :', json.dumps(par_regle, ensure_ascii=False))
    print('  %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    main()

"""Vérifie la partie cliquable construite.

Usage :  python3 -I verifier.py <NN>
Contrôles :
 1. decisions.json est valide (pages, index, libellés, cibles) ;
 2. aucun élément « à décider » ;
 3. chaque page de la galerie a sa page construite, rien de plus (pages retirées absentes) ;
 4. chaque élément cliquable de la page construite porte la marque de sa décision (data-essai) et, pour un lien, le bon href ;
 5. chaque href / src / url() local pointe un fichier de la sortie ; aucune adresse extérieure, formulaire, gestionnaire on…, script externe ;
 6. aucun lien vers une page retirée ;
 7. chaque page est atteignable depuis index.html ; information : atteignables depuis « Commencer » par les seuls liens des pages ;
 8. reliure (_reliure.json, relier.py) : seulement des éléments « hors » (menu, contenu, en-tête, fenêtre), vers une page construite d'une autre partie, marqués lien-partie.
Code de sortie 0 si tout est bon.
"""
import os
import re
import sys

sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
from commun import *  # noqa: E402,F403
import decisions  # noqa: E402

MARQUE = {'page': 'lien', 'hors': 'hors', 'a_dessiner': 'manque', 'affichage': 'affichage', 'sans_effet': 'sans-effet'}
VERS_PARTIE = re.compile(r'^\.\./([0-9A-Za-z][0-9A-Za-z-]*)/([^/?#]+)\.html$')


def charger_reliure(nn):
    f = os.path.join('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur', '_reliure.json')
    if not os.path.isfile(f):
        return {}
    import json
    with open(f, encoding='utf8') as o:
        liens = json.load(o)['liens'].get(nn, {})
    # « |x » : lien de repli vers le même écran d'un autre compte (relier.py), sans effet sur la page visée
    return {n: {i: (r[:-2] if r.endswith('|x') else r) for i, r in d.items()} for n, d in liens.items()}


def accueil_d_un_autre_membre(nn, p, e, x):
    """Finitions W26 (M1) : exception étroite à la règle 7. Une entrée de dossier du menu d'un compte de cabinet (« NNNN Nom »),
    posée à la main « au plus proche » et marquée « Autre exemple », peut mener à l'accueil du même dossier dessiné pour un
    autre membre du même cabinet (table ACCUEILS_DES_DOSSIERS de relier.py, numéro de dossier égal), comme relier.py le fait
    entre parties. Toute autre cible d'un autre compte reste une erreur : autre dossier, page qui n'est pas un accueil de la
    table, lien non marqué, décision mécanique, compte de l'autre côté."""
    return False  # vérification : exception retirée
    from relier import ACCUEILS_DES_DOSSIERS, DOSSIER  # noqa: E402
    m = DOSSIER.match(norm(e['libelle']))
    if e['zone'] != 'menu' or not m or x.get('action') != 'page' or not x.get('autre_exemple') \
            or not x.get('au_plus_proche') or x.get('source') == 'mecanique':
        return False
    if (m.group(1), '%s:%s' % (nn, x['cible'])) not in {(d, c) for _, d, c in ACCUEILS_DES_DOSSIERS}:
        return False
    return famille_du_compte(p['compte']) == 'cabinet' and autre_exemple(p['compte'], x['compte_cible']) is True


def dans_pied(el):
    return any(p.get('id') == 'essai-pied' for p in el.parents)


def main():
    if len(sys.argv) != 2 or not nom_partie_ok(sys.argv[1]):
        raise SystemExit('usage : python3 -I verifier.py <NN>')
    nn = sys.argv[1]
    inv, dec = decisions.charger(nn)
    final, erreurs, stats = decisions.fusionner(inv, dec)
    erreurs = list(erreurs)
    sortie = os.path.join(dossier_sortie(nn), 'sortie')
    if not os.path.isdir(sortie):
        raise SystemExit('Partie %s : lancer construire.py' % nn)
    pages = {p['page']: p for p in inv['pages']}
    retirees = set(inv.get('pages_retirees', []))
    # 8. reliure des entrées de menu entre parties (_reliure.json) : seulement une entrée de menu « hors », vers une page construite d'une autre partie
    reliure = charger_reliure(nn)
    n_relies = 0
    for n_, dd_ in reliure.items():
        for i_, r_ in dd_.items():
            if n_ not in pages or int(i_) >= len(pages[n_]['elements']):
                erreurs.append('reliure : %s #%s inconnu de l\'inventaire' % (n_, i_))
                continue
            e_ = pages[n_]['elements'][int(i_)]
            if final[n_][int(i_)]['action'] != 'hors' or e_['zone'] not in ('menu', 'contenu', 'entete', 'fenetre'):
                erreurs.append('reliure : %s #%s « %s » n\'est pas un élément « hors » (relancer relier.py)' % (n_, i_, e_['libelle']))
                continue
            mm_, c_ = (r_[:-2] if r_.endswith('|x') else r_).split(':', 1)
            if mm_ == nn or not os.path.isfile(os.path.join(dossier_sortie(mm_), 'sortie', c_ + '.html')):
                erreurs.append('reliure : %s #%s « %s » vers %s, page absente d\'une autre partie' % (n_, i_, e_['libelle'], r_))
            n_relies += 1
    # règle 7 : un lien d'entrée de menu ou d'en-tête mène à une page du même compte, ou à une page sans compte
    # (la page de connexion, après « Déconnexion »), ou (W25) à la même page d'un compte de la même sorte, marquée « Autre exemple »,
    # ou (finitions W26, M1) une entrée de dossier vers l'accueil du même dossier d'un autre membre du cabinet, marquée « Autre exemple »
    for n_, p_ in pages.items():
        for e_ in p_['elements']:
            x_ = final[n_][e_['i']]
            if e_['zone'] in ('menu', 'entete') and x_['action'] == 'page' and x_['cible'] != n_ \
                    and norm(pages[x_['cible']]['compte']) \
                    and not meme_compte(pages[x_['cible']]['compte'], p_['compte']) \
                    and not menu_autre_exemple(p_['compte'], pages[x_['cible']]['compte']) \
                    and not accueil_d_un_autre_membre(nn, p_, e_, dict(x_, compte_cible=pages[x_['cible']]['compte'])):
                erreurs.append('%s #%d « %s » : entrée de menu ou d\'en-tête vers %s, qui est la page d\'un autre compte (règle 7)' % (n_, e_['i'], e_['libelle'], x_['cible']))
    # le fond d'une fenêtre (voile) ferme la fenêtre : un geste d'affichage, jamais un lien vers une autre page ni un élément « hors »
    for n_, p_ in pages.items():
        for e_ in p_['elements']:
            x_ = final[n_][e_['i']]
            if (e_.get('data_a') in ('mclose-bg', 'm1fermerfenetre-fond') or {'ov', 'voile', 'pile-m__voile', 'modal-fige'} & set(e_.get('classes') or [])) \
                    and x_['action'] in ('page', 'hors'):
                erreurs.append('%s #%d : fond de fenêtre (voile) décidé « %s » : il ne peut être qu\'un geste d\'affichage' % (n_, e_['i'], x_['action']))
    # 2. à décider
    restants = [(n, i) for n, dd in final.items() for i, x in dd.items() if x['action'] is None and pages[n]['elements'][i]['zone'] != 'note']
    for n, i in restants[:50]:
        erreurs.append('%s #%d « %s » : encore à décider' % (n, i, pages[n]['elements'][i]['libelle']))
    if len(restants) > 50:
        erreurs.append('… et %d autres éléments à décider' % (len(restants) - 50))
    # 3. fichiers
    fichiers = {f[:-5] for f in os.listdir(sortie) if f.endswith('.html')}
    for n in pages:
        if n not in fichiers:
            erreurs.append('%s : page construite absente' % n)
    for f in sorted(fichiers - set(pages) - {'index'}):
        erreurs.append('%s : page construite qui n\'est pas dans la galerie' % f)
    if 'index' not in fichiers:
        erreurs.append('index.html absent')
    graphe = {}
    n_el = 0
    par_marque = {}
    for n in sorted(fichiers):
        chemin = os.path.join(sortie, n + '.html')
        soup = BeautifulSoup(lire_fichier(chemin), 'html.parser')
        cibles = set()
        # 5. href, src, url()
        for tag in soup.find_all(['a', 'link', 'area']):
            v = tag.get('href')
            if v is None:
                continue
            if re.match(r'^(https?:)?//', v.strip()):
                erreurs.append('%s : adresse extérieure %s' % (n, v[:80]))
                continue
            v = v.strip()
            if not v or v.startswith(('#', 'data:', 'mailto:')):
                if v in ('', '#'):
                    erreurs.append('%s : href nu « %s »' % (n, v))
                continue
            base = re.split(r'[?#]', v)[0]
            mp = VERS_PARTIE.match(base)
            if mp:
                if mp.group(1) == nn or not os.path.isfile(os.path.join(dossier_sortie(mp.group(1)), 'sortie', mp.group(2) + '.html')):
                    erreurs.append('%s : lien vers une autre partie introuvable %s' % (n, v))
                continue
            if not os.path.isfile(os.path.join(sortie, base)):
                erreurs.append('%s : href introuvable %s' % (n, v))
            else:
                cibles.add(base)
                if base.endswith('.html') and base[:-5] in retirees:
                    erreurs.append('%s : lien vers la page retirée %s' % (n, base))
        for tag in soup.find_all(src=True):
            v = tag['src'].strip()
            if re.match(r'^(https?:)?//', v):
                erreurs.append('%s : ressource extérieure %s' % (n, v[:80]))
            elif not v.startswith('data:') and not os.path.isfile(os.path.join(sortie, v)):
                erreurs.append('%s : src introuvable %s' % (n, v[:80]))
        for st in soup.find_all('style'):
            for u in re.findall(r'url\(\s*[\'"]?([^\'")]+)', st.string or ''):
                if re.match(r'^(https?:)?//', u.strip()):
                    erreurs.append('%s : url() extérieure %s' % (n, u[:80]))
                elif not u.startswith(('data:', '#')) and not os.path.isfile(os.path.join(sortie, u)):
                    erreurs.append('%s : url() introuvable %s' % (n, u[:80]))
        for tag in soup.find_all(True):
            for k in tag.attrs:
                if k.startswith('on'):
                    erreurs.append('%s : attribut %s sur <%s>' % (n, k, tag.name))
            if tag.name in ('form', 'iframe', 'object', 'embed'):
                erreurs.append('%s : balise <%s>' % (n, tag.name))
            if tag.name == 'script':
                if tag.get('src'):
                    erreurs.append('%s : script externe' % n)
                elif re.search(r'fetch|XMLHttpRequest|WebSocket|localStorage|indexedDB|sendBeacon|location\.|eval\(', tag.string or ''):
                    erreurs.append('%s : script suspect' % n)
        graphe[n + '.html'] = cibles
        # 4. marques
        if n in pages:
            # le lien mis dans un `summary` (classe essai-dans) n'est pas un élément de plus : il porte le href du `summary`
            els = [d for d in extraire(soup) if not dans_pied(d['el']) and 'essai-dans' not in (d['el'].get('class') or [])]
            inv_els = pages[n]['elements']
            if len(els) != len(inv_els):
                erreurs.append('%s : %d éléments cliquables dans la page construite, %d attendus' % (n, len(els), len(inv_els)))
                continue
            for d, e in zip(els, inv_els):
                if e['zone'] == 'note':
                    continue
                x = final[n][e['i']]
                n_el += 1
                m = d['el'].get('data-essai')
                par_marque[m] = par_marque.get(m, 0) + 1
                if x['action'] is None:
                    continue
                r = reliure.get(n, {}).get(str(e['i']))
                if r and x['action'] == 'hors':
                    mm, c = r.split(':', 1)
                    lien = d['el'].find('a', class_='essai-dans') if d['el'].name == 'summary' else d['el']
                    if m != 'lien-partie':
                        erreurs.append('%s #%d « %s » : marque %s au lieu de lien-partie' % (n, e['i'], e['libelle'], m))
                    elif lien is None or lien.name != 'a' or lien.get('href') != '../%s/%s.html' % (mm, c):
                        erreurs.append('%s #%d « %s » : href %s au lieu de ../%s/%s.html' % (n, e['i'], e['libelle'], d['el'].get('href'), mm, c))
                    continue
                attendu = 'lien-exemple' if x.get('autre_exemple') else MARQUE[x['action']]
                if m != attendu:
                    erreurs.append('%s #%d « %s » : marque %s au lieu de %s' % (n, e['i'], e['libelle'], m, attendu))
                elif x['action'] == 'page':
                    lien = d['el'].find('a', class_='essai-dans') if d['el'].name == 'summary' else d['el']
                    if lien is None or lien.name != 'a' or lien.get('href') != x['cible'] + '.html':
                        erreurs.append('%s #%d « %s » : href %s au lieu de %s.html' % (n, e['i'], e['libelle'], d['el'].get('href'), x['cible']))
                elif x['action'] in ('hors', 'a_dessiner'):
                    if d['el'].name == 'a' and d['el'].get('href') not in ('#sans-effet',):
                        erreurs.append('%s #%d « %s » : un élément grisé garde un href %s' % (n, e['i'], e['libelle'], d['el'].get('href')))
    # 7. accessibilité
    vus, pile = set(), ['index.html']
    while pile:
        x = pile.pop()
        if x in vus or x not in graphe:
            continue
        vus.add(x)
        pile.extend(graphe[x])
    for f in sorted(fichiers):
        if f + '.html' not in vus:
            erreurs.append('%s : non atteignable depuis index.html' % f)
    m = re.search(r'<a class="go" href="([^"]+)">Commencer</a>', lire_fichier(os.path.join(sortie, 'index.html')))
    depuis_c = set()
    if m:
        pile = [m.group(1)]
        while pile:
            x = pile.pop()
            if x in depuis_c or x not in graphe:
                continue
            depuis_c.add(x)
            pile.extend(c for c in graphe[x] if c != 'index.html')
    else:
        erreurs.append('index.html : lien « Commencer » absent')
    print('partie %s · pages construites : %d (index compris : %d)' % (nn, len(pages), len(fichiers)))
    print('  éléments cliquables contrôlés : %d ; décisions : %d mécaniques, %d par règle, %d par élément, %d à décider' % (
        n_el, stats['mecanique'], stats['regle'], stats['element'], stats['a_decider']))
    print('  marques : %s' % ', '.join('%s %d' % (k, v) for k, v in sorted(par_marque.items(), key=lambda kv: str(kv[0]))))
    print('  entrées de menu reliées à une autre partie : %d' % n_relies)
    print('  atteignables depuis index.html : %d / %d' % (len(vus & {f + '.html' for f in fichiers}), len(fichiers)))
    print('  atteignables depuis « Commencer » par les seuls liens des pages : %d / %d' % (len(depuis_c & {n + '.html' for n in pages}), len(pages)))
    if erreurs:
        print('\nERREURS (%d) :' % len(erreurs))
        for e in erreurs[:200]:
            print('  ', e)
        return 1
    print('\nRÉSULTAT : OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())

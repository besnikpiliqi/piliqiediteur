"""Fusion de l'inventaire et de decisions.json : la décision finale de chaque élément cliquable.

Priorité : `elements` (page + index) > `regles` (clé de geste) > décision mécanique de l'inventaire.
Un fichier de décisions ne change jamais une décision mécanique, sauf par `elements`, ou par une règle
portant `"remplace": true`.
"""
import fnmatch
import re
import os

from commun import *  # noqa: F403

ACTIONS = ('page', 'hors', 'a_dessiner', 'affichage', 'sans_effet', 'proposition')
REGLE_DE_ACTION = {'proposition': 4, 'page': 2, 'hors': 3, 'a_dessiner': 3, 'affichage': 5, 'sans_effet': 6}


def charger(nn):
    inv = lire_json(os.path.join(dossier_sortie(nn), 'inventaire.json'))
    if inv is None:
        raise SystemExit('Partie %s : lancer d\'abord inventaire.py' % nn)
    dec = lire_json(os.path.join(dossier_sortie(nn), 'decisions.json'), {})
    return inv, dec


def _valider_entree(ent, pages, ou):
    """Retourne la liste des erreurs d'une entrée de décision."""
    err = []
    a = ent.get('decision')
    if a not in ACTIONS:
        err.append('%s : decision « %s » inconnue (attendu : %s)' % (ou, a, ', '.join(ACTIONS)))
        return err
    if a == 'proposition':
        return err
    if a == 'page':
        c = ent.get('cible')
        if c not in pages:
            err.append('%s : cible « %s » n\'est pas une page courante de la partie' % (ou, c))
    if a == 'a_dessiner' and not ent.get('ecran'):
        err.append('%s : « a_dessiner » demande `ecran` (description courte de l\'écran manquant)' % ou)
    if not ent.get('raison'):
        err.append('%s : `raison` manquante (une phrase courte)' % ou)
    return err


def _cle_ok(motif, cle):
    """Une clé de règle est la clé exacte d'un geste, ou un motif avec `*` (ex. `menu|*|abonnement` pour tous les comptes)."""
    if not motif:
        return False
    if motif == cle:
        return True
    return '*' in motif and fnmatch.fnmatchcase(cle, motif)


def fusionner(inv, dec):
    """Retourne (final, erreurs, stats).

    final : {page: {index: décision finale}} ; chaque décision finale a au moins
            action, regle, source ('mecanique'|'regle'|'element'), motif ; et selon l'action
            cible / cible_hors / candidats_hors / ecran / au_plus_proche.
    """
    erreurs = []
    pages = {p['page']: p for p in inv['pages']}
    noms = set(pages)
    final = {n: {} for n in pages}
    stats = {'mecanique': 0, 'regle': 0, 'element': 0, 'a_decider': 0}
    # entrées par élément
    par_el = {}
    for k, ent in enumerate(dec.get('elements', [])):
        ou = 'elements[%d]' % k
        n, i = ent.get('page'), ent.get('index')
        if n not in pages:
            erreurs.append('%s : page « %s » inconnue' % (ou, n))
            continue
        els = pages[n]['elements']
        if not isinstance(i, int) or not (0 <= i < len(els)):
            erreurs.append('%s : index %s hors limites pour %s' % (ou, i, n))
            continue
        lib = ent.get('libelle', ent.get('label'))
        if lib is None:
            erreurs.append('%s : `libelle` manquant (contrôle que l\'élément n\'a pas changé)' % ou)
            continue
        if norm(lib) != norm(els[i]['libelle']):
            erreurs.append('%s : le libellé « %s » ne correspond plus à « %s » (%s #%d) : relancer inventaire.py et relire' % (
                ou, lib, els[i]['libelle'], n, i))
            continue
        erreurs += _valider_entree(ent, noms, ou)
        if (n, i) in par_el:
            erreurs.append('%s : (%s, %d) décidé deux fois' % (ou, n, i))
        par_el[(n, i)] = ent
    regles = dec.get('regles', [])
    for k, r in enumerate(regles):
        ou = 'regles[%d]' % k
        if not r.get('cle'):
            erreurs.append('%s : `cle` manquante' % ou)
        erreurs += _valider_entree(r, noms, ou)
    cles_connues = {e['cle'] for p in inv['pages'] for e in p['elements']}
    for k, r in enumerate(regles):
        if r.get('cle') and not any(_cle_ok(r['cle'], c) for c in cles_connues):
            erreurs.append('regles[%d] : clé « %s » inconnue de l\'inventaire' % (k, r['cle']))
    for n, p in pages.items():
        for e in p['elements']:
            i = e['i']
            d = e['decision']
            res = None
            ent = par_el.get((n, i))
            if ent is not None:
                res = _depuis_entree(ent, 'element', d)
            else:
                for r in regles:
                    if not _cle_ok(r.get('cle'), e['cle']):
                        continue
                    if d['etat'] == 'decide' and not r.get('remplace'):
                        continue
                    pg = r.get('pages')
                    if pg and not any(fnmatch.fnmatch(n, x) for x in ([pg] if isinstance(pg, str) else pg)):
                        continue
                    res = _depuis_entree(r, 'regle', d)
                    break
            if res is None:
                if d['etat'] == 'decide':
                    res = dict(d)
                    res['source'] = 'mecanique'
                    stats['mecanique'] += 1
                else:
                    res = {'action': None, 'regle': d.get('regle_prevue'), 'source': 'a_decider', 'motif': d['motif'],
                           'suggestions': d.get('suggestions', [])}
                    stats['a_decider'] += 1
            else:
                if res.get('erreur'):
                    erreurs.append('%s #%d « %s » : %s' % (n, i, e['libelle'], res.pop('erreur')))
                stats[res['source']] += 1
            final[n][i] = res
    # lien de contenu vers le même écran dessiné pour un autre compte d'exemple, du même côté (société ou cabinet) : permis, marqué ;
    # d'un compte de cabinet vers un compte de société, ou l'inverse : refusé (on change d'espace par le menu du même compte)
    for n, p in pages.items():
        for e in p['elements']:
            x = final[n][e['i']]
            # W25 : entrée de menu ou d'en-tête vers la même page d'un autre compte de la même sorte : marquée « Autre exemple »
            # finitions W26 (22/12/2026) : ou, posée « au plus proche » à la main, vers un autre compte du même côté
            # (accueil d'un dossier pris chez un autre membre du cabinet)
            if x['action'] == 'page' and x['cible'] != n and e['zone'] in ('menu', 'entete') \
                    and (menu_autre_exemple(p['compte'], pages[x['cible']]['compte'])
                         or x.get('au_plus_proche') and x['source'] != 'mecanique'
                         and autre_exemple(p['compte'], pages[x['cible']]['compte'])):
                x['autre_exemple'] = True
            if x['action'] != 'page' or x['cible'] == n or e['zone'] in ('menu', 'entete', 'note'):
                continue
            if x['source'] != 'mecanique' and re.search(r'introuvable|non-ouverte|non-autorise|erreur-', x['cible']) \
                    and (x.get('au_plus_proche') or LABELS_FERMER.match(norm(e['libelle'])) or LABELS_RETOUR.match(norm(e['libelle']))):
                erreurs.append('%s #%d « %s » : un « Fermer »/« Annuler »/« Retour » mène à la page d\'erreur %s : prendre la page d\'où l\'on vient la plus proche' % (
                    n, e['i'], e['libelle'], x['cible']))
            ae = autre_exemple(p['compte'], pages[x['cible']]['compte'])
            lib_n = norm(e['libelle'])
            if ae or (x.get('au_plus_proche') and x['source'] != 'mecanique'
                      and not LABELS_FERMER.match(lib_n) and not LABELS_RETOUR.match(lib_n)):
                # autre compte d'exemple, ou même compte avec d'autres données (« au plus proche » d'un bouton
                # qui n'est pas un « Fermer ») : lien marqué « Autre exemple »
                x['autre_exemple'] = True
            elif ae is None and x['source'] != 'mecanique':
                erreurs.append('%s #%d « %s » : lien vers %s, page d\'un compte de l\'autre côté (cabinet ↔ société) (« %s » → « %s ») : '
                               'un lien de contenu mène au même compte, ou au même écran d\'un autre compte d\'exemple du même côté' % (
                                   n, e['i'], e['libelle'], x['cible'], p['compte'][:60], pages[x['cible']]['compte'][:60]))
    return final, erreurs, stats


def _depuis_entree(ent, source, dinv=None):
    a = ent['decision']
    if a == 'proposition':
        prop = (dinv or {}).get('proposition')
        if not prop:
            return {'action': None, 'source': source, 'motif': 'proposition absente', 'regle': 4, 'erreur': 'aucune proposition de l\'inventaire pour cet élément (donner une cible)'}
        ent = dict(ent, decision='page', cible=prop['page'], au_plus_proche=True)
        a = 'page'
    res = {'action': a, 'source': source, 'motif': ent.get('raison', ''), 'regle': ent.get('regle') or REGLE_DE_ACTION[a]}
    if ent.get('au_plus_proche'):
        res['au_plus_proche'] = True
        res['regle'] = 4
    if a == 'page':
        res['cible'] = ent['cible']
    if a == 'hors':
        res['cible_hors'] = ent.get('cible_hors')
        res['candidats_hors'] = ent.get('candidats_hors', [])
    if a == 'a_dessiner':
        res['ecran'] = ent['ecran']
    return res

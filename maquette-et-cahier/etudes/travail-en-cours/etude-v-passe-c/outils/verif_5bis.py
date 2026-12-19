"""Vérification 5 bis de la porte de la passe C, sur une mesure déjà faite (outils/mesurer.py, mesurer_par) : la porte
(porte-passe-c.py) et son essai hors de la maquette (outils/essai_5bis.py) appellent la même fonction.

problemes(changees, mes, origine) rend la liste des problèmes, dans l'ordre des pages :
  - toute alerte « contraste » (ou page non mesurée) ;
  - en sombre, tout texte qui tenait déjà le seuil AA (4,5:1, 3:1 pour un grand texte ; texte désactivé hors compte) et dont la
    couleur ou le fond change, comparé à la page d'avant (page du commit de base, ou origine d'une page à part), hors de la raison
    de l'aperçu (« apercu__raison ») des deux pages de palette_c.SOMBRE_SEULEMENT, sous le seuil sur les lignes en attente
    (LIGNE_GRIS_300) ;
  - toute fenêtre ouverte que la bande recouvre.
origine : dictionnaire page à part → page d'origine (les autres pages sont leur propre origine).
"""
import palette_c as C


def _r(x):
    return ('%.2f' % x).replace('.', ',')


def problemes(changees, mes, origine):
    pb = []
    for rel in changees:
        for var, al in sorted((mes.get(rel) or {}).items()):
            if not isinstance(al, list):
                continue
            for a in al:
                if 'erreur' in a:
                    pb.append('page non mesurée (%s) : %s' % (var, rel))
                else:
                    pb.append('contraste %s %s : « %s » %s, %s sur %s (%s) %s' % (var, _r(a['ratio']), a['texte'][:30], a['el'],
                                                                               a['fg'], a['bg'],
                                                                               (a.get('couleur') or {}).get('sel', '?'), rel))
        # une déclaration sombre que la page donne déjà et qui tient le seuil AA ne change pas (mesure/teinte-300-gardee.txt) ; seule
        # exception : la raison de l'aperçu des pages de SOMBRE_SEULEMENT, sous le seuil sur les lignes en attente (LIGNE_GRIS_300)
        for var, dif in sorted((mes.get(rel) or {}).items()):
            if not (var.startswith('sombre') and var.endswith(':diff')):
                continue
            for d in dif.get('d', []):
                if d.get('desactive') or d['r_av'] < (3 if d.get('grand') else 4.5):
                    continue
                if (d['fg_av'], d['bg_av']) == (d['fg_ap'], d['bg_ap']):
                    continue
                if 'apercu__raison' in d['el'] and origine.get(rel, rel) in C.SOMBRE_SEULEMENT['.apercu__raison']:
                    continue
                pb.append('couleur sombre déjà au seuil changée %s : « %s » %s, %s sur %s (%s) → %s (%s) : %s' % (
                    var, d['texte'][:30], d['el'], d['fg_av'], d['bg_av'], _r(d['r_av']), d['fg_ap'], _r(d['r_ap']), rel))
        for w, f in sorted(((mes.get(rel) or {}).get('fenetre') or {}).items()):
            if f.get('recouvre'):
                pb.append('fenêtre ouverte et bande se recouvrent à %s px (bas de la bande %s, haut de la fenêtre %s, dessus : %s) : %s' % (
                    w, f.get('bas_bande'), f.get('haut_fenetre'), f.get('dessus'), rel))
    return pb

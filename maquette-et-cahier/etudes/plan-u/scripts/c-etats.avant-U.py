"""Contrôle « états » : chaque mot d'état a sa pastille de couleur, et un même état a la même couleur partout (ecrans.md l. 64 :
« chaque état a une couleur et un mot »).

Usage : python3 -I c-etats.py [--commit 4f55a495] [--sortie resultats/<date>/etats.json]

Erreurs :
 - sans pastille : cellule d'une colonne « État » ou « Statut » écrite en texte nu ; une erreur par mot d'état et par tableau (le
   nombre de lignes est donné), pas une par ligne ;
 - couleur : dans une même partie, un état (même mot) dont la couleur diffère de celle de la majorité des pages de la partie (le
   nombre de pages de chaque couleur est donné) ; les familles de couleur sont celles des classes des pastilles (vert, orange, rouge,
   bleu, accent, neutre) ;
 - couleur (mot partagé) : un même mot d'une couleur dans certaines parties et d'une autre dans d'autres, chaque partie étant d'une
   seule couleur : soit c'est le même état (la couleur des parties minoritaires est fausse), soit le mot nomme deux états (l'un des
   deux doit changer de mot). Compté à part.
Les pastilles qui ne sont pas des états (marques « Ajout », « Nouveau », tri, filtres, type de client) ne comptent pas.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

H_ETAT = re.compile(r'^(État|Statut|Etat|État de la ligne)\s*[↓↑]?$', re.I)
SRC = 'ecrans.md l. 64 (« chaque état a une couleur et un mot »)'


def cle_etat(t):
    t = c.ns(t).strip()
    t = re.sub(r'^[✓✔✗✕!⚠·•\s]+', '', t)
    t = re.sub(r'\s*\(?\d[\d  ]*\)?$', '', t)  # « En retard 3 » → « En retard »
    t = re.sub(r'\s+(le|depuis le|du|au)\s+\d{2}/\d{2}(/\d{4})?.*$', '', t)
    return t[:40]


def mot_etat(t):
    """Le mot de l'état, sans sa date ni son complément (« Vendu le 29/11 » → « Vendu », « En stockdepuis 3 jours » → « En stock »)."""
    t = cle_etat(t)
    m = re.match(r'^(.*?)(?:\s+(?:depuis|par|le|du|au)\b|(?<=\w)depuis\b|(?<=[a-zé])par\s|\d|$)', t)
    return (m.group(1) if m and m.group(1) else t).strip()


def neutre(coul):
    return 'neutre' if coul in ('gris', 'défaut', None, '') else coul


def main():
    commit, S, V, reg = c.charger()
    err, notes = [], []
    lexique = collections.Counter()
    couleurs = collections.defaultdict(lambda: collections.defaultdict(set))
    sans = collections.defaultdict(list)  # (page, tableau, mot de l'état) → lignes sans pastille : une erreur par mot et par tableau
    for p, v in V.items():
        for ti, t in enumerate(v.get('tableaux', [])):
            cols = [c.ns(x).strip() for x in t['cols']]
            ie = next((i for i, h in enumerate(cols) if H_ETAT.match(h)), None)
            if ie is None:
                continue
            for li, l in enumerate(t['lignes']):
                if l['th'] or len(l['c']) != len(cols) or ie >= len(l['c']):
                    continue
                tx = c.ns(l['c'][ie]).strip()
                if not tx or tx in ('—', '–', '-'):
                    continue
                ps = [x for x in l.get('p', []) if x[0] and x[0] in tx]
                if not ps:
                    sans[(p, ti, mot_etat(tx))].append((li, tx, ' | '.join(l['c'])[:140], cols[ie]))
                else:
                    lexique[cle_etat(ps[0][0])] += 1
        for x in v.get('pastilles', []):
            if x.get('tete') and H_ETAT.match(c.ns(x['tete']).strip()):
                lexique[cle_etat(x['t'])] += 1
    for (p, ti, mot), ls in sorted(sans.items()):
        li, tx, lig, col = ls[0]
        err.append(c.erreur(p, '%s (%s ; ex. : %s)' % (tx[:60], '%d ligne%s' % (len(ls), 's' if len(ls) > 1 else ''), lig), 'le mot de l’état dans sa pastille de couleur', SRC,
                            genre='sans pastille', ou='tableau %d, colonne « %s », lignes %s' % (ti + 1, col, ', '.join(str(x[0] + 1) for x in ls[:12]) + ('…' if len(ls) > 12 else '')),
                            etat=mot, lignes=len(ls)))
    for p, v in V.items():
        for x in v.get('pastilles', []):
            k = cle_etat(x['t'])
            if x.get('coul', 'défaut') is None:
                continue  # couleur propre au dessin (modificateur BEM) : comptée comme pastille, pas comparée
            if lexique.get(k, 0) >= 2 or (x.get('tete') and H_ETAT.match(c.ns(x['tete']).strip())):
                couleurs[k][neutre(x.get('coul'))].add(p)
    # Même état, même couleur. Un mot peut nommer deux états dans deux parties (« Déposée » d'une déclaration, « Déposée » d'une
    # facture reçue) : dans une partie, la couleur minoritaire est une erreur (« couleur ») ; entre parties qui ont chacune une seule
    # couleur, la couleur des parties minoritaires est comptée à part (« couleur (mot partagé) »), à trancher : même état ou non.
    def partie(p):
        return (S.get(p) or {}).get('partie')

    def resume(cs):
        return ', '.join('%s : %d' % (a, len(b)) for a, b in sorted(cs.items(), key=lambda kv: (-len(kv[1]), kv[0])))

    for k, cs in couleurs.items():
        if len(cs) < 2:
            continue
        glob = sorted(cs.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        par = collections.defaultdict(lambda: collections.defaultdict(set))
        for coul, ps in cs.items():
            for p in ps:
                par[partie(p)][coul].add(p)
        couleur_partie = {}
        for pa, pcs in par.items():
            o = sorted(pcs.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            if len(o) == 1:
                couleur_partie[pa] = o[0][0]
                continue
            if len(o[0][1]) == len(o[1][1]):
                gmaj = [c_ for c_, _ in glob if c_ in pcs]
                if len(cs[gmaj[0]]) == len(cs[gmaj[1]]) if len(gmaj) > 1 else False:
                    notes.append('« %s », partie %s : couleurs à égalité (%s), signalé sans compter' % (k, pa, resume(pcs)))
                    continue
                maj = gmaj[0]
            else:
                maj = o[0][0]
            couleur_partie[pa] = maj
            for coul, ps in o:
                if coul == maj:
                    continue
                for p in sorted(ps):
                    err.append(c.erreur(p, '« %s » en %s' % (k, coul), 'en %s, comme les autres pages de la partie %s (%s)' % (maj, pa, resume(pcs)),
                                        SRC, genre='couleur', partie=pa))
        cp = collections.defaultdict(set)
        for pa, coul in couleur_partie.items():
            cp[coul] |= par[pa][coul]
        if len(cp) > 1:
            o = sorted(cp.items(), key=lambda kv: (-len(kv[1]), kv[0]))
            if len(o[0][1]) == len(o[1][1]):
                notes.append('« %s » : couleurs à égalité entre parties (%s) : aucune majorité, signalé sans compter' % (k, resume(cp)))
                continue
            maj = o[0][0]
            parties_maj = sorted(str(pa) for pa, coul in couleur_partie.items() if coul == maj)
            for coul, ps in o[1:]:
                for p in sorted(ps):
                    err.append(c.erreur(p, '« %s » en %s (partie %s)' % (k, coul, partie(p)),
                                        'en %s, comme dans les parties %s (%s) ; ou bien ce mot nomme ici un autre état, qui doit avoir un autre mot' % (maj, ', '.join(parties_maj), resume(cs)),
                                        SRC, genre='couleur (mot partagé)', partie=partie(p)))
    notes.append('%d mots d’état lus dans les colonnes « État » et « Statut »' % len(lexique))
    c.finir('etats', err, notes, commit)


if __name__ == '__main__':
    main()

"""Lot W25 : contrôle d'un fichier de propositions de liens (agents du lot W25, boutons restants).
Chaque proposition : {"partie", "page", "index", "libelle", "decision": page|hors|affichage|sans_effet|a_dessiner|laisser,
"cible" (decision page : une page de la même partie) ou "cible_hors" ("NN:page", une page d'une autre partie), "raison", "au_plus_proche"?, "ecran"? (a_dessiner)}.
Refuse : élément inconnu ou libellé différent, page cible inexistante, lien de menu ou d'en-tête vers un autre compte (hors même sorte de compte),
lien de contenu entre un compte de cabinet et un compte de société.
Usage : python3 -I controle-propositions.py <fichier.json>"""
import json
import os
import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/outils')
import integrer as I  # noqa: E402
from commun import meme_compte, norm, autre_exemple, menu_autre_exemple  # noqa: E402

DECISIONS = {'page', 'hors', 'affichage', 'sans_effet', 'a_dessiner', 'laisser'}


def compte_de(nn, page):
    try:
        return I.P(nn).pages[page]['compte']
    except (KeyError, FileNotFoundError):
        return None


def permis(zone, a, b):
    if zone in ('menu', 'entete'):
        return not norm(b) or meme_compte(a, b) or menu_autre_exemple(a, b)
    return autre_exemple(a, b) is not None


def main():
    props = json.load(open(sys.argv[1], encoding='utf8'))
    bons, fautes = 0, []
    vus = set()
    for k, x in enumerate(props):
        try:
            nn, pg, i = x['partie'], x['page'], int(x['index'])
            P = I.P(nn)
            e = P.pages[pg]['elements'][i]
        except (KeyError, IndexError, ValueError, FileNotFoundError) as ex:
            fautes.append('[%d] élément inconnu (%s)' % (k, ex)); continue
        if (nn, pg, i) in vus:
            fautes.append('[%d] %s:%s #%d en double' % (k, nn, pg, i)); continue
        vus.add((nn, pg, i))
        if (e.get('libelle') or '').strip() != (x.get('libelle') or '').strip():
            fautes.append('[%d] %s:%s #%d libellé « %s » au lieu de « %s »' % (k, nn, pg, i, x.get('libelle'), e.get('libelle'))); continue
        d = x.get('decision')
        if d not in DECISIONS:
            fautes.append('[%d] décision inconnue %s' % (k, d)); continue
        if not (x.get('raison') or '').strip():
            fautes.append('[%d] raison absente' % k); continue
        a, zone = P.pages[pg]['compte'], e.get('zone')
        if d in ('page', 'hors'):
            if d == 'page':
                mm, cible = nn, x.get('cible') or ''
            else:
                if ':' not in (x.get('cible_hors') or ''):
                    fautes.append('[%d] cible_hors absente ou mal écrite' % k); continue
                mm, cible = x['cible_hors'].split(':', 1)
                if mm == nn:
                    fautes.append('[%d] cible_hors dans la même partie : écrire decision "page"' % k); continue
            b = compte_de(mm, cible)
            if b is None:
                fautes.append('[%d] %s:%s #%d « %s » : page cible introuvable %s:%s' % (k, nn, pg, i, e.get('libelle'), mm, cible)); continue
            if cible == pg and d == 'page':
                fautes.append('[%d] %s:%s #%d : lien vers la page elle-même (écrire "affichage")' % (k, nn, pg, i)); continue
            if not permis(zone, a, b):
                fautes.append('[%d] %s:%s #%d « %s » (%s) : lien refusé de « %s » vers « %s » (%s:%s)' % (k, nn, pg, i, e.get('libelle'), zone, a, b, mm, cible)); continue
        bons += 1
    print('%d propositions bonnes, %d fautes' % (bons, len(fautes)))
    for f in fautes:
        print('  ' + f)


if __name__ == '__main__':
    main()

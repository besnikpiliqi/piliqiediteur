import re, sys, os
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24k')
import refaire as R
from marques import sans_marques
from refaire import *

AV = W + 'travail/W24k/avant/'
PRINC = [n for n, ch, so, src in LISTE if so in ('principale', 'correction')]

def ol_bounds(s):
    a = s.index('<ol class="verif-parcours"')
    b = s.index('</ol>', a) + len('</ol>')
    return a, b

def faire(n, chemin, sorte, maxh=None):
    s, rows, rem = R.construire(n, chemin, sorte)
    nom = chemin.split('/')[-1]
    extra_rem = []
    if 'etapes-depliees' in nom:
        a, b = ol_bounds(s)
        ol = s[a:b]
        nouv = R.liste_etapes(ol, marge=True)
        nouv = nouv.replace('Inviter vos clients</a></div></li>', 'Inviter vos clients</a><p>6 dossiers liés</p></div></li>')
        assert '6 dossiers liés' in nouv
        s = s[:a] + nouv + s[b:]
        extra_rem.append(('<b>Ajout</b> · les huit étapes dans l’ordre de la règle, avec leur libellé des pages « accueil cabinet non actif » et « accueil sans dossier » : code du courrier, code d’activité, Ordre, membres et experts-comptables déclarés, clients invités, équipe de chaque dossier (cabinets.md l. 30), puis régime de TVA et « Votre TVA avant PILIQI » (societe-et-etablissements.md l. 60 ; declaration-de-tva.md l. 19).',
                          '<b>Ajout</b> · les huit étapes dans l’ordre de la règle, avec leur libellé des pages « accueil cabinet non actif » et « accueil sans dossier » : code du courrier, code d’activité, Ordre, membres et experts-comptables déclarés, clients invités, équipe de chaque dossier (cabinets.md l. 30), puis régime de TVA et « Votre TVA avant PILIQI » (societe-et-etablissements.md l. 60 ; declaration-de-tva.md l. 19) ; elles se lisent en liste à cocher comme sur 209 : rond vert coché, titre en lien, date dessous ; le nombre « 6 dossiers liés » est celui du filtre « Liés » de la liste des dossiers.'))
    if 'accueil-cabinet-non-actif' in nom or 'accueil-sans-dossier' in nom:
        a, b = ol_bounds(s)
        s = s[:a] + R.liste_etapes(s[a:b], marge=False) + s[b:]
    if 'accueil-cabinet-non-actif' in nom:
        i = s.index('Vos étapes</h2>')
        fin = s.index('</section>', i) + len('</section>')
        txt = ('Votre cabinet est validé ; son code d’activité est en cours de contrôle par l’éditeur (déposé le 02/12/2027) : '
               'il ne peut pas encore inviter, lier ni lire un client, et travaille ses dossiers non liés.')
        s = s[:fin] + R.carte_verification(txt, '009 900 119') + s[fin:]
        extra_rem.append(('<b>Retiré</b> · rien : toutes les cartes de 209 sont reprises ou remplacées (« Vérification du cabinet » par « Vos étapes »).',
                          '<b>Retiré</b> · rien de 209 sauf « Ma démonstration » (demonstration.md l. 18) : « Vérification du cabinet » (phrase d’état et SIREN) revient, au propriétaire, tant que la vérification reste à finir (cabinets.md l. 40) ; « Vos étapes » reprend la liste à cocher de 209 ; « Vos clients » est le tableau « Vos dossiers », ici ses deux dossiers non liés.'))
    if 'accueil-cabinet-suspendu' in nom:
        extra_rem.append(('<b>Changé</b> · la liste ne dit plus que le nom, l’état et le rôle de chaque dossier.',
                          '<b>Changé</b> · la liste ne dit plus que le nom, l’état et le rôle de chaque dossier, dans le tableau de 209 réduit à ces trois colonnes ; « Ouvrir » y est refusé (cadenas), car une lecture chez un client exige un cabinet actif (cabinets.md l. 35).'))
    if nom == 'R13.1-accueil-proprietaire.html':
        extra_rem.append(('le détail est dans la page « Vérification ».', 'le détail est dans la page « Vérification » ; la carte « Vérification du cabinet » de 209 ne revient que tant que la vérification reste à finir (cabinets.md l. 40).'))
    s = sans_marques(s)
    # style
    assert '<style id="w24k">' not in s
    css = R.CSS
    if maxh: css = css.replace('</style>', '@media (max-width:640px){main.main{max-height:%dpx}}</style>' % maxh)
    s = s.replace('</head>', css + '</head>', 1)
    s = R.maj_bande(s, R.LI_NEUF, extra_rem + R.BANDE_COMMUNE)
    return s

if __name__ == '__main__':
    quoi = [int(x) for x in sys.argv[1:]] or PRINC
    for n, ch, so, src in LISTE:
        if n in quoi and so in ('principale', 'correction'):
            out = faire(n, ch, so)
            open(EC + ch, 'w', encoding='utf-8').write(out)
            print('écrit', n, ch, len(out))
    # 2e passe : la page ne dépasse jamais 8190 px à 390 (limite des images)
    import subprocess, json
    chs = [ch for n, ch, so, src in LISTE if n in quoi and so in ('principale', 'correction')]
    r = json.loads(subprocess.check_output(['node', W + 'travail/W24k/top390.js'] + chs, env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g']).decode().strip())))
    for n, ch, so, src in LISTE:
        if ch in r and r[ch]['doc'] > 8190:
            maxh = 8190 - r[ch]['top'] - 4
            out = faire(n, ch, so, maxh)
            open(EC + ch, 'w', encoding='utf-8').write(out)
            print('hauteur limitée', n, ch, r[ch], '->', maxh)

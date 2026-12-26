"""Vérification 2 de la vague A : trois corrections de liens, marquées « W29 » dans w20.json et decisions.json des parties.
 - partie 20 : le « Refuser » d'un compte bancaire à confirmer ouvre la fenêtre de refus du compte, et non le refus d'une
   facture reçue en doublon ;
 - partie 12 : « Fermer » et « Annuler » de la clôture du livre de police ferment la fenêtre sur place, au lieu d'ouvrir la
   page qui porte une autre fenêtre (« Nouveau dépôt ») ;
 - partie 06 : « Ma caisse » de la fiche F6.10 (R. Diallo, vendeur) ouvre la page que ce menu ouvre déjà sur sa page de
   référence (REF-9), marquée « Autre exemple ».
Se relance sans effet. Usage : python3 -I corrections2_w29.py [--ecrire]"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from caisses_w29 import MOT, lire, ecrire  # noqa: E402
from commun import norm  # noqa: E402

REFUS = 'N20.3-refuser-le-compte-motif-obligatoire'
FENETRE_REFUS = {'decision': 'page', 'cible': REFUS,
                 'raison': 'W29 : refuser le compte à confirmer : la fenêtre de refus du compte, même fournisseur'}
FERMER = {'decision': 'affichage',
          'raison': 'W29 : la fenêtre se ferme sur place et montre le livre de police dessous (règle 4)'}
MA_CAISSE = {'decision': 'page', 'cible': 'E6.6-ma-caisse-especes-a-part', 'au_plus_proche': True,
             'raison': 'W29 : « Ma caisse » d’un vendeur, la page que ce menu ouvre sur REF-9 (autre vendeur)'}
# (partie, page, libellé, zone, décision)
BOUTONS = [('20', 'N20.3-compte-bancaire-a-confirmer-proprietaire', 'Refuser', 'contenu', FENETRE_REFUS),
           ('20', 'N20.3-confirmer-le-compte', 'Refuser', 'fenetre', FENETRE_REFUS),
           ('12', 'N12.1-cloture-livre-police-etablissement', 'Fermer', 'fenetre', FERMER),
           ('12', 'N12.1-cloture-livre-police-etablissement', 'Annuler', 'fenetre', FERMER),
           ('06', 'F6.10-fiche-ticket-sans-bouton-avoir', 'Ma caisse', 'menu', MA_CAISSE)]


def main():
    faire = '--ecrire' in sys.argv
    par = {}
    for nn, page, libelle, zone, base in BOUTONS:
        inv = {p['page']: p['elements'] for p in lire(MOT + 'parties/%s/inventaire.json' % nn)['pages']}
        c = [e for e in inv[page] if norm(e['libelle']) == norm(libelle) and e['zone'] == zone]
        assert len(c) == 1, (nn, page, libelle, zone, len(c))
        if base.get('cible'):
            assert base['cible'] in inv, (nn, base['cible'])
        e = c[0]
        d = dict(base, w20='W29', w16='nouveau', page=page, index=e['i'], libelle=e['libelle'])
        par.setdefault(nn, []).append(d)
        print(nn, page, e['i'], e['libelle'], '->', d['decision'], d.get('cible', ''))
    for nn, neuves in par.items():
        fd, fw = MOT + 'parties/%s/decisions.json' % nn, MOT + 'parties/%s/w20.json' % nn
        dec = lire(fd)
        w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
        cles = {(d['page'], d['index']): d for d in neuves}
        for liste, cle in ((dec, 'elements'), (w, 'entrees')):
            faits, sortie = set(), []
            for x in liste.get(cle, []):
                k = (x.get('page'), x.get('index'))
                if k in cles:
                    if k not in faits:
                        sortie.append(cles[k])
                        faits.add(k)
                else:
                    sortie.append(x)
            liste[cle] = sortie + [d for k, d in cles.items() if k not in faits]
        if faire:
            ecrire(fd, dec)
            ecrire(fw, w)
    return 0


if __name__ == '__main__':
    sys.exit(main())

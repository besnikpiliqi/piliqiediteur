"""Vague A : décisions des boutons que le redessin a fait naître ou changés (menu « Caisse » et raccourcis du propriétaire,
« Nouvelle facture », « Nouveau paiement », menu de la fiche F6.10 vue par un vendeur, cibles « MTR » du tableau de bord de
Rennes). Entrées marquées « W29 » dans w20.json et decisions.json des parties ; se relance sans effet.

Usage : python3 -I caisses_w29.py [--ecrire]"""
import collections
import json
import os
import re
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
MOT = R + 'maquette-cliquable/moteur/'
ICI = R + 'etude-w20/travail/W29-proprietaire-vend/integration/'
sys.path.insert(0, MOT)
from commun import norm  # noqa: E402

RENNES = '09-exemples', 'N9.8-ecran-rr-rennes-renovation-mobile-express-rrn-me'
NOUVELLE = 'Nouvelle facture', 'Nouveau paiement N'


def lire(f):
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def ecrire(f, d):
    brut = open(f, encoding='utf-8').read() if os.path.isfile(f) else None
    forme = (1, '')
    if brut is not None:
        for ind in (1, 2, None, 0, 4):
            for fin in ('', '\n'):
                if json.dumps(json.loads(brut), ensure_ascii=False, indent=ind) + fin == brut:
                    forme = (ind, fin)
                    break
    with open(f, 'w', encoding='utf-8') as h:
        h.write(json.dumps(d, ensure_ascii=False, indent=forme[0]) + forme[1])


def etablissement(p):
    for e in p['elements']:
        m = e['zone'] == 'menu' and re.match(r'^[A-Z]{2} (.+) · ([A-Z]{3})$', e['libelle'])
        if m:
            nom = re.sub(r'\s+[A-ZÀ-Þ’\'&. -]{3,}$', '', m.group(1))
            return nom, m.group(2)
    raise SystemExit('pas de sélecteur d’établissement : %s' % p['page'])


def personne(compte):
    return re.sub(r'^[A-Z]{2} ', '', compte.split(' Propriétaire')[0]) + ', propriétaire'


def cibles_de_rennes(e):
    """(clé, valeur) de la décision d'une cible « MTR » du tableau de bord de Rennes, lue sur son data-r."""
    d = json.loads(e['data_r'])
    t, x, f = d.get('t'), d.get('x'), d.get('f')
    nom = norm(e['libelle'])
    plus_proche = 'Rennes : la page de Rennes la plus proche (%s)'

    def lien(cible, quoi):
        nn, pg = cible.split(':', 1)
        dec = {'decision': 'page', 'cible': pg} if nn == RENNES[0] else {'decision': 'hors', 'cible_hors': cible}
        dec.update(au_plus_proche=True, raison=plus_proche % quoi)
        return dec

    def manque(ecran):
        return {'decision': 'a_dessiner', 'ecran': '%s de Rennes · Rénovation, vu par S. Haddad, propriétaire' % ecran,
                'raison': 'W29 : aucun écran de Rennes pour ce geste ; jamais la page de Montreuil'}
    if t == 'factures':
        if x == 'new':
            return lien('08:E8.3-facture-chantier-situation', 'créer une facture d’un chantier')
        if f == 'retard':
            return lien('08:E8.4-fiche-facture-retenue-echue', 'facture en retard')
        if f == 'encaisser':
            return lien('08:E8.4-fiche-facture-retenue-echue', 'facture avec un montant à encaisser')
        if f == 'brouillon':
            return manque('« Factures » en brouillon')
        if x and x.startswith('f') and nom.startswith('TK-'):
            return manque('Fiche du ticket %s' % nom)
        return lien('08:E8.4-fiche-facture-chantier', 'fiche d’une facture d’un chantier')
    if t == 'devis':
        if x == 'new':
            return lien('08:E8.2-devis-chantier', 'créer un devis de chantier')
        return manque('Liste des « Devis »')
    if t == 'achats':
        if x == 'new':
            return manque('« Nouvelle facture d’achat »')
        return lien('09-exemples:X9.8-facture-recue-sous-traitance', 'facture d’achat reçue')
    if t == 'avoirs':
        return lien('08:E8.4-fiche-avoir-situation', 'fiche d’un avoir')
    if t == 'releves':
        return manque('« Les caisses »')
    if t == 'produits':
        return manque('Fiche « %s »' % nom if x else '« Produits » en stock bas')
    raise SystemExit('cible non prévue : %s %s' % (nom, e['data_r']))


def main():
    faire = '--ecrire' in sys.argv
    neuves = collections.defaultdict(list)
    parties = sorted(d for d in os.listdir(MOT + 'parties') if os.path.isfile(MOT + 'parties/%s/inventaire.json' % d))

    def poser(nn, pg, e, dec):
        d = dict(dec)
        d['raison'] = d['raison'] if d['raison'].startswith('W29') else 'W29 : ' + d['raison']
        d.update(w20='W29', w16='nouveau', page=pg, index=e['i'], libelle=e['libelle'])
        neuves[nn].append(d)

    def caisse(nn, p, e):
        nom, _ = etablissement(p)
        poser(nn, p['page'], e, {'decision': 'a_dessiner',
                                 'ecran': '« Caisse » de l’établissement de %s vu par %s' % (nom, personne(p['compte'])),
                                 'raison': 'la caisse de ce compte dans cet établissement n’est pas dessinée ; jamais celle '
                                           'd’un autre compte ni d’un autre établissement'})

    for nn in parties:
        for p in lire(MOT + 'parties/%s/inventaire.json' % nn)['pages']:
            compte, pg = p['compte'], p['page']
            proprio = ' Propriétaire' in compte and not compte.startswith('CD ')
            if (nn, pg) == RENNES:
                mtr = [e for e in p['elements'] if e['zone'] == 'contenu' and e.get('data_r') and json.loads(e['data_r']).get('g') == 'MTR']
                if len(mtr) != 24:
                    raise SystemExit('Rennes : %d cibles MTR au lieu de 24' % len(mtr))
                for e in mtr:
                    poser(nn, pg, e, cibles_de_rennes(e))
            for e in p['elements']:
                lib = e['libelle']
                if pg == 'F6.10-fiche-ticket-sans-bouton-avoir' and nn == '06':
                    if e['zone'] == 'menu' and lib == 'Ma caisse':
                        # les seules pages « Ma caisse » sont dans la partie 6, et d'un autre vendeur : relier.py ne les prend pas
                        poser(nn, pg, e, {'decision': 'a_dessiner',
                                          'ecran': '« Ma caisse » de l’établissement de Montreuil · Croix-de-Chavaux vue par R. Diallo, vendeur',
                                          'raison': 'aucune page « Ma caisse » de ce compte'})
                    if e['zone'] == 'menu' and lib in ('Avoirs', 'Paiements'):
                        poser(nn, pg, e, {'decision': 'hors', 'raison': 'menu du vendeur, relié par relier.py comme sur ses autres pages'})
                    continue
                if not proprio:
                    continue
                if nn == '06' and pg.startswith('N6.10-') and e['zone'] == 'menu' and lib == 'Factures' and compte.startswith('SH '):
                    # la seule page « Factures » de S. Haddad dans la partie était F6.10, vue maintenant par R. Diallo
                    poser(nn, pg, e, {'decision': 'hors', 'raison': 'menu « Factures » : relié par relier.py à une page du même compte '
                                                                   '(F6.10 est maintenant vue par un vendeur)'})
                if lib == 'Caisse' and e['zone'] in ('menu', 'contenu'):
                    caisse(nn, p, e)
                elif (nn, pg) != RENNES and e['zone'] == 'contenu' and lib == 'Nouvelle facture' and pg.startswith('E23.9-'):
                    poser(nn, pg, e, {'decision': 'hors', 'cible_hors': '06:E6.9-facture-reference-et-adresses',
                                      'raison': '« Nouvelle facture » : créer une facture à Montreuil, comme sur le tableau de bord (E11.1)'})
                elif e['zone'] == 'contenu' and lib.startswith('Nouveau paiement') and pg.startswith('N26.20-paiements'):
                    poser(nn, pg, e, {'decision': 'hors', 'cible_hors': '06:E6.11-paiement-titres-restaurant-et-bulle',
                                      'raison': '« Nouveau paiement » : créer un paiement à Montreuil, comme sur la liste des paiements (N6.10)'})
    for nn, ns in neuves.items():
        cles = {(x['page'], x['index']) for x in ns}
        assert len(cles) == len(ns), nn
        fd, fw = MOT + 'parties/%s/decisions.json' % nn, MOT + 'parties/%s/w20.json' % nn
        dec = lire(fd)
        w = lire(fw) if os.path.isfile(fw) else {'partie': nn, 'entrees': []}
        dec['elements'] = [x for x in dec.get('elements', []) if (x.get('page'), x.get('index')) not in cles] + ns
        w['entrees'] = [x for x in w['entrees'] if (x['page'], x['index']) not in cles] + ns
        if faire:
            ecrire(fd, dec)
            ecrire(fw, w)
    ecrire(ICI + 'caisses-w29.json', neuves)
    c = collections.Counter((nn, x['libelle'] if x['libelle'] in ('Caisse',) else 'autre', x['decision']) for nn, ns in neuves.items() for x in ns)
    for k, v in sorted(c.items()):
        print(k, v)
    print('total', sum(c.values()), 'écrit' if faire else 'essai à blanc')
    print(sorted({x['ecran'] for ns in neuves.values() for x in ns if x['decision'] == 'a_dessiner'}))
    return 0


if __name__ == '__main__':
    sys.exit(main())

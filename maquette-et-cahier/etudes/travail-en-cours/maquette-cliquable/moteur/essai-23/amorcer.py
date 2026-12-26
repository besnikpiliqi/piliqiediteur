"""Amorce parties/23/decisions.json à partir des deux essais manuels de la partie 23 (« haut » et « moyen »).

Usage :  python3 -I essai-23/amorcer.py
Pour chaque élément « à décider » de l'inventaire de la partie 23 :
  - les deux essais choisissent pareil  -> on prend ce choix                            (source : accord)
  - ils diffèrent -> on applique la politique fixée (tables ci-dessous, relues à la main) (source : politique)
Le résultat est un `decisions.json` ordinaire (même format que pour toute autre partie).
"""
import collections
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.dirname(ICI))
from lire_essais import ESSAIS, lire  # noqa: E402
from commun import *  # noqa: E402,F403

NN = '23'

# --- politique pour les désaccords -------------------------------------------------------------
# cle -> 'H' (choix de l'essai haut), 'M' (choix de l'essai moyen), ou 'AFF' (geste d'affichage)
POLITIQUE = {
    'contenu|lien de paiement|': ('H', 'bouton « Lien de paiement » d\'une fiche à lien ouvert : la fenêtre « Nouveau lien »'),
    'contenu|nouveau lien|': ('H', 'bouton « Nouveau lien » : la fenêtre « Nouveau lien »'),
    'contenu|voir le message envoyé|': ('M', 'le message envoyé d\'un envoi du lien est l\'aperçu E23.2 (page de la partie : règle 2) ; l\'autre message n\'est dessiné nulle part'),
    'contenu|envoyer par e-mail|fenv': ('H', 'la seule fenêtre d\'envoi dessinée est celle de la facture FAC-MTR-2027-000394 : saut de facture assumé, règle 2'),
    'contenu|relancer|frel': ('H', 'relance : la page de la fenêtre'),
    'contenu|affecter|': ('H', 'ligne de Stripe : la fenêtre d\'affectation dessinée ; autre ligne : écran de la partie Banque'),
    'contenu|noter|go': ('H', '« Noter » de l\'« À faire » ouvre la fiche de la facture où l\'on note le remboursement'),
    'contenu|connecter un autre compte|': ('H', 'même fenêtre de connexion du compte Stripe'),
    'contenu|connecter votre compte stripe|': ('H', 'la fenêtre de connexion'),
    'contenu|couper le compte|': ('H', 'la fenêtre de coupure'),
    'contenu|contre-passer|pacp': ('H', 'la fenêtre de contre-passation'),
    'contenu|valider|': ('H', 'ligne de Stripe : l\'état « affecté » ; autre ligne : écran de la partie Banque du cabinet'),
    'contenu|banque|': ('H', 'onglet courant du dossier'),
    'contenu|ouvrir|': ('M', 'la ligne « Banque » de la page Intégrations ouvre la banque de la société, dessinée dans la partie'),
    'contenu|afficher|go': ('H', 'afficher le détail d\'une ligne du journal : écran d\'une autre partie'),
    'contenu|clôture ↕|': ('AFF', 'tri d\'une colonne : change l\'affichage'),
    'contenu|afficher les lignes suivantes de la page|': ('AFF', 'pagination : change l\'affichage'),
    'menu|SH S. Haddad Propriétaire · SAS Mobile Express|mo mobile express siren': ('H', 'la carte de la société ouvre son tableau de bord'),
    'menu|AB A. Bernard Administrateur de tous les établissements|mo mobile express siren': ('H', 'la carte de la société ouvre son tableau de bord'),
    'menu|AB A. Bernard Administrateur de tous les établissements|tableau de bord': ('H', 'tableau de bord de la société'),
    'menu|SH S. Haddad Propriétaire · SAS Mobile Express|clôtures de caisse': ('HORS', 'la page de la partie qui montre cette entrée est celle d\'un autre compte (règle 7 : même compte exigé) ; l\'écran est dessiné dans la partie 6'),
}
# écran dessiné ailleurs (règle 3) : cle -> (page visée, mots-clés de titre si pas de page fixe)
HORS_VERS = {
    'contenu|affecter|': '11:N11.7-affecter-une-operation',
    'contenu|télécharger le pdf|pdf': '12:F12.9-facture-pdf',
    'contenu|contre-passer l’affectation|': '11:N11.7-contre-passer-l-affectation',
    'contenu|contre-passer|pacp': '06:E6.3-contre-passer-motif',
    'contenu|encaisser|fenc': '06:E6.3-encaisser-titres-restaurant-et-date',
    'menu|SH S. Haddad Propriétaire · SAS Mobile Express|clôtures de caisse': '06:F6.1-clotures-chaque-jour',
}
# écrans de la partie 23 jamais dessinés, repris du rapport de l'essai « haut »
DESSINER = {
    'contenu|tk-mtr--|go': 'Fiche d’un ticket de caisse',
    'contenu|voir le message envoyé|': 'E-mail « Reçu de paiement » d’une facture payée en ligne',
    'contenu|créer ma démonstration|demcree': 'Création de la démonstration de la société',
    'contenu|annuler la nomination|m1nomannuler': 'Annulation de la nomination d’un administrateur',
    'contenu|garder|m1nomgarder': 'Nomination d’un administrateur gardée',
    'contenu|voir les chiffres|grvoir': 'Chiffres détaillés d’un graphique du tableau de bord',
    'contenu|voir les chiffres|grmvoir': 'Chiffres détaillés d’un graphique du tableau de bord',
    'contenu|lire l’avis|': 'Avis de l’éditeur à lire',
    'contenu|lire l’annonce|': 'Annonce de l’éditeur à lire',
    'contenu|vérifié après appel|': 'Confirmation « vérifié après appel » d’une alerte',
}
# libellés qui désignent un document dont la fiche est dessinée dans une autre partie (achats, avoirs, devis, factures, ventes)
DOC_AILLEURS = re.compile(r'(ach-|av-|fac-|tk-|devis|facture|avoir|paiement|encaisser|client|produit|stock|caisse|crédit de tva|banque|relevé|pièce|ticket)', re.I)
STOP = set('de la le les des une aux avec dans pour sur par que qui est pas son ses cette vos votre notre leur plus tout tous'.split())


def table_dessin_haut():
    """(page, libellé) -> description de l'écran, lue dans le rapport de l'essai « haut » (§ 4)."""
    texte = open(ESSAIS + '/partie-23/rapport.md', encoding='utf8').read()
    i = texte.index('## 4.')
    j = texte.index('Remarque :', i)
    res = {}
    for ligne in texte[i:j].splitlines():
        if not ligne.startswith('| ') or ligne.startswith('| Écran') or ligne.startswith('|---'):
            continue
        c = [x.strip() for x in ligne.strip('|').split('|')]
        if len(c) < 3:
            continue
        ecran = c[0]
        for m in re.finditer(r'`([^`]+)` → « ([^»]+) »', c[2]):
            res[(m.group(1), m.group(2))] = ecran
    return res


def classe_vers_decision(cl, e, P, ecrans_haut, glob_titres, source):
    """Convertit une classe d'essai en entrée de décision."""
    lib = e['libelle']
    cle = e['cle']
    if cl.startswith('lien:'):
        return {'decision': 'page', 'cible': cl[5:]}
    if cl == 'hors':
        d = {'decision': 'hors'}
        cib = HORS_VERS.get(cle)
        if cib is None:
            cb = e['decision'].get('candidats_hors') or []
            cib = cb[0] if cb else None
        d['cible_hors'] = cib
        return d
    if cl == 'a-dessiner':
        return {'decision': 'a_dessiner', 'ecran': ecrans_haut.get((P, lib)) or DESSINER.get(cle) or 'Écran résultat de « %s » (non dessiné)' % lib}
    if cl == 'desactive':
        return {'decision': 'sans_effet'}
    return {'decision': 'affichage'}


def trouver_hors(lib, glob_titres):
    """Cherche dans les titres des autres parties un écran qui porte un mot du libellé (au moins 5 lettres)."""
    mt = {m for m in mots(lib) if len(m) >= 5 and m not in STOP}
    if not mt:
        return None
    best = None
    for k, t in glob_titres.items():
        c = len(mt & set(mots(t)))
        if c and (best is None or c > best[0]):
            best = (c, k)
    return best[1] if best else None


def main():
    haut = lire(ESSAIS + '/partie-23')
    moy = lire(ESSAIS + '/partie-23-moyen')
    inv = lire_json(os.path.join(PARTIES, NN, 'inventaire.json'))
    ecrans_haut = table_dessin_haut()
    glob = lire_json(os.path.join(PARTIES, '_global.json'))
    glob_titres = {k: v['titre'] for k, v in glob.items() if v['partie'] != NN}
    COMPTES = {p['page']: p['compte'] for p in inv['pages']}
    entrees = []  # (page, index, libellé, cle, entrée, origine)
    manques = []
    for p in inv['pages']:
        n = p['page']
        occ = collections.Counter()
        for e in p['elements']:
            occ[e['libelle']] += 1
            if e['decision']['etat'] != 'a_decider':
                continue
            k = (e['libelle'], occ[e['libelle']])
            H, M = haut[n].get(k), moy[n].get(k)
            cle = e['cle']
            dec = e['decision']
            sug = dec.get('suggestions') or []
            fermer = cle.startswith('fenetre|') and re.match(r'^(fermer|annuler)', e['libelle'].lower())
            # origine
            if H is not None and H == M:
                ent = classe_vers_decision(H, e, n, ecrans_haut, glob_titres, 'accord')
                ent['raison'] = 'les deux essais manuels choisissent pareil'
                orig = 'accord'
            else:
                orig = 'politique'
                if fermer:
                    # règle 4 : la page sous la fenêtre ; sinon la plus proche
                    if H and H.startswith('lien:') and H[5:] != n:
                        cible = H[5:]
                    elif M and M.startswith('lien:') and M[5:] != n:
                        cible = M[5:]
                    elif sug:
                        cible = sug[0]['page']
                    else:
                        cible = None
                    prop = dec.get('proposition')
                    if cible and prop and prop['page'] == cible:
                        ent = {'decision': 'proposition',
                               'raison': 'fermer la fenêtre : l\'état exact de la page dessous n\'est pas dessiné, la page la plus proche est celle que propose l\'inventaire (règle 4)'}
                    elif cible:
                        ent = {'decision': 'page', 'cible': cible, 'au_plus_proche': True,
                               'raison': 'fermer la fenêtre : l\'état exact de la page dessous n\'est pas dessiné, la page la plus proche (règle 4)'}
                    else:
                        ent = {'decision': 'hors', 'cible_hors': None, 'raison': 'fermer : retour sur un écran d\'une autre partie'}
                elif cle in POLITIQUE:
                    choix, why = POLITIQUE[cle]
                    if choix == 'H':
                        cl = H
                    elif choix == 'M':
                        cl = M
                    elif choix == 'AFF':
                        cl = 'sans-lien'
                    else:
                        cl = 'hors'
                    if cl is None:
                        manques.append((n, e['i'], e['libelle'], H, M))
                        continue
                    ent = classe_vers_decision(cl, e, n, ecrans_haut, glob_titres, 'politique')
                    ent['raison'] = why
                elif H is not None and M is not None and {H.split(':')[0], M.split(':')[0]} == {'hors', 'a-dessiner'}:
                    # politique 3 : « hors » seulement si un écran dessiné ailleurs montre le résultat
                    cib = HORS_VERS.get(cle)
                    if cib is None:
                        cb = dec.get('candidats_hors') or []
                        cib = cb[0] if cb else None
                    if cle in DESSINER:
                        ent = {'decision': 'a_dessiner', 'ecran': ecrans_haut.get((n, e['libelle'])) or DESSINER.get(cle) or 'Écran résultat de « %s » (dessiné nulle part)' % e['libelle'],
                               'raison': 'aucune page dessinée dans la maquette ne montre ce résultat (recherche dans les titres des autres parties)'}
                    else:
                        ent = {'decision': 'hors', 'cible_hors': cib, 'raison': 'résultat : écran d\'une autre partie de la maquette' + ((' (titre : %s)' % glob_titres.get(cib, '')[:60]) if cib else ' ; la page visée reste à relier')}
                else:
                    # reste décidé à la main : l'essai « haut » (le seul qui connaît l'écran, ou celui qui nomme une page de la partie)
                    cl = H or M
                    if cl is None:
                        manques.append((n, e['i'], e['libelle'], H, M))
                        continue
                    ent = classe_vers_decision(cl, e, n, ecrans_haut, glob_titres, 'main')
                    ent['raison'] = 'choix à la main : le résultat est la page de la partie la plus proche de ce que montre l\'essai « haut »'
                    orig = 'main'
            # règle 7 : une entrée de menu ou d'en-tête ne mène qu'à une page du même compte ; sinon règle 3
            if e['zone'] in ('menu', 'entete') and ent.get('decision') == 'page' and ent.get('cible') != n:
                cp = COMPTES.get(ent['cible'])
                if cp is not None and cp != COMPTES[n]:
                    lk = cle_label(e['libelle'])
                    ail = [k for k, v in glob.items() if v['partie'] != NN and v['compte'] == COMPTES[n]
                           and not v['a_fenetre'] and lk in {cle_label(x) for x in v['menu_actif']}]
                    if ail:
                        ent = {'decision': 'hors', 'cible_hors': ail[0],
                               'raison': 'règle 7 : la page de la partie que montrent les essais est celle d\'un autre compte ; l\'écran de ce compte est dessiné dans une autre partie'}
                    else:
                        ent = {'decision': 'a_dessiner', 'ecran': 'Écran « %s » du menu (%s)' % (e['libelle'], COMPTES[n][:50]),
                               'raison': 'règle 7 : la page de la partie que montrent les essais est celle d\'un autre compte ; l\'écran de ce compte n\'est dessiné nulle part'}
            ent.update({'page': n, 'index': e['i'], 'libelle': e['libelle']})
            entrees.append((n, e['i'], e['libelle'], cle, ent, orig))
    return inv, entrees, manques


if __name__ == '__main__':
    inv, entrees, manques = main()
    print('à décider :', sum(1 for p in inv['pages'] for e in p['elements'] if e['decision']['etat'] == 'a_decider'))
    print('amorcés :', len(entrees), collections.Counter(o for *_, o in entrees))
    print('non résolus :', len(manques))
    for m in manques[:60]:
        print('  ', m)
    # compression : une règle par clé quand toutes les entrées de la clé sont identiques
    par_cle = collections.defaultdict(list)
    for n, i, lib, cle, ent, orig in entrees:
        par_cle[cle].append((n, i, ent, orig))
    total_cle = collections.Counter()
    for p in inv['pages']:
        for e in p['elements']:
            if e['decision']['etat'] == 'a_decider':
                total_cle[e['cle']] += 1
    regles, elements = [], []
    sig = lambda ent: (ent['decision'], ent.get('cible'), ent.get('cible_hors'), ent.get('ecran'), ent.get('au_plus_proche'))
    for cle, lst in par_cle.items():
        s = {sig(x[2]) for x in lst}
        if len(s) == 1 and len(lst) == total_cle[cle] and len(lst) > 1 and not any(x[2].get('au_plus_proche') for x in lst) and True:
            ent = dict(lst[0][2])
            for k in ('page', 'index', 'libelle'):
                ent.pop(k, None)
            ent['cle'] = cle
            regles.append(ent)
        else:
            for n, i, ent, orig in lst:
                elements.append(ent)
    dec = {
        'partie': NN,
        'commencer': 'N23.8-compte-de-la-societe-non-branche',
        'regles': regles,
        'elements': elements,
    }
    ecrire_json(os.path.join(PARTIES, NN, 'decisions.json'), dec)
    print('decisions.json : %d règles (clés), %d éléments' % (len(regles), len(elements)))

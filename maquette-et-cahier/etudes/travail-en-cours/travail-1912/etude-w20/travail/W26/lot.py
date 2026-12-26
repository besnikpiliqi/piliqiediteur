"""W26a : écrit lots/W26a.json (pages nouvelles, pages dont la barre change, pages dont la bande est corrigée)
et lots/W26a-liens-pages-corrigees.json (cible de chaque onglet ajouté, et des onglets existants qui mènent à une page
de refus ou du propriétaire), d'après matrice.json et le plan d'onglets.py. Lit les pages telles qu'avant onglets.py :
les copies « avant » quand elles existent."""
import json, os, re, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import onglets as O
import matrice as M

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
TROIS = O.TROIS

# données reprises pour les pages du propriétaire (aucun chiffre nouveau)
DONNEES = {
    'R18.1-onglets-proprietaire-paie-0702-claire-d': 'images-module-18/N18.2-cabinet-dossier-sans-signataire.html (paie de 0702 vue par Sarah V.) : totaux du mois et état des DSN seulement',
    'R18.1-onglets-proprietaire-juridique-0702-claire-d': 'images-module-18/R18.3-juridique-delai-passe.html (juridique de 0702 vu par Marc L.), sans aucun geste',
    'R18.1-onglets-proprietaire-juridique-0641-claire-d': 'images-module-18/R18.3-juridique-comptes-a-approuver.html (juridique de 0641 vu par Marc L.), sans aucun geste',
}


def decision_inventaire(nn, e):
    d = e.get('decision') or {}
    a = d.get('action')
    if a == 'page' and d.get('cible'):
        return '%s:%s' % (nn, d['cible'])
    if a == 'hors' and d.get('cible_hors'):
        return d['cible_hors']
    if a in ('affichage', 'sans_effet'):
        return 'affichage'
    return None


def main():
    m = json.load(open(os.path.join(ICI, 'matrice.json')))
    cells = {(c['compte'], tuple(c['roles']), c['dossier'], c['onglet']): c for c in m['cellules']}
    par_cle = O.matrice()
    invs = O.inventaires()
    liens, probs = [], []
    barre_changee, bande_corrigee = [], []
    cpt = collections.Counter()
    for x in O.cibles():
        src, edits, info = O.plan_page(x, par_cle, depuis_avant=True)
        page = os.path.basename(x['f'])[:-5]
        ins = [t for t, _ in info['insertions']]
        if ins:
            barre_changee.append(x['f'])
        if any(k in ('remplacée', 'retirée') for k, _ in info['bande']):
            bande_corrigee.append(x['f'])
        pers, roles, d = info['cle']
        labs_avant = [O.norm(l) for l in info['barre']['labs']]
        actif = [O.norm(info['barre']['labs'][i]) for i in info['barre']['on']]
        for o in TROIS:
            if o in actif:
                continue
            c = cells.get((pers, roles, d, o))
            if c is None:
                probs.append('%s : pas de cellule pour %s / %s / %s / %s' % (page, pers, roles, d, o)); continue
            ajoute = o in ins
            if not ajoute and c['sorte'] != 'nouvelle' and c['issue'] == 'contenu':
                continue       # onglet déjà là, qui mène à une page de contenu : sa décision reste
            if c['cible'] is None:
                probs.append('%s « %s » : aucune cible (%s)' % (page, o, c['raison'])); continue
            # éléments de même libellé avant l'onglet dans la page (entrée de menu) : déclarés d'abord, avec leur cible
            parts = invs.get(page, [])
            if parts:
                nn, els = parts[0]
                n = len(labs_avant)
                debut = next((i for i in range(len(els) - n + 1)
                              if [O.norm(e['libelle']) for e in els[i:i + n]] == labs_avant), None)
                if debut is None:
                    probs.append('%s : barre introuvable dans l’inventaire de la partie %s' % (page, nn)); continue
                avant = [e for e in els[:debut] if O.norm(e['libelle']) == o]
                for e in avant:
                    cb = decision_inventaire(nn, e)
                    if cb is None:
                        probs.append('%s : « %s » #%d (%s) sans décision lisible' % (page, o, e['i'], e['zone'])); continue
                    if not any(l['page'] == page and l['libelle'] == o and l.get('rang') == 'avant-%d' % e['i'] for l in liens):
                        liens.append({'page': page, 'libelle': o, 'cible': cb, 'rang': 'avant-%d' % e['i'],
                                      'raison': 'élément de même libellé avant l’onglet (%s) : sa cible actuelle, gardée' % e['zone']})
                        cpt['menu_garde'] += 1
            else:
                cpt['page_hors_maquette_cliquable'] += 1
            liens.append({'page': page, 'libelle': o, 'cible': c['cible'], 'issue': c['issue'], 'sorte': c['sorte'],
                          'onglet_ajoute': ajoute, 'raison': c['raison']})
            cpt['onglet_ajoute' if ajoute else 'onglet_existant_repointe'] += 1
    # pages nouvelles
    ecrans = []
    pages_de = collections.defaultdict(list)
    for l in liens:
        if l.get('sorte') == 'nouvelle':
            pages_de[l['cible'].split(':', 1)[1]].append(l)
    ctx = {os.path.basename(x['f'])[:-5]: x for x in O.cibles()}
    fen = {}
    for nn in sorted(os.listdir(O.MOT)):
        f = os.path.join(O.MOT, nn, 'inventaire.json')
        if os.path.isfile(f):
            for q in json.load(open(f))['pages']:
                fen[q['page']] = fen.get(q['page'], False) or bool(q.get('a_fenetre'))
    cle_pages = collections.defaultdict(list)
    for c in m['cellules']:
        cle_pages[(c['compte'], tuple(c['roles']), c['dossier'])] = c['pages_barre']
    for k, p in enumerate(m['pages_nouvelles'], 1):
        nom = p['page_nouvelle']
        ls = pages_de.get(nom, [])
        etat0 = re.compile(r'suspendu|non-verifie|introuvable|erreur|palette|cloche|menu-compte')
        ls.sort(key=lambda l: (fen.get(l['page'], True), bool(etat0.search(l['page'])), not l['onglet_ajoute'], bool(ctx[l['page']]['dialog']), not ctx[l['page']]['cliquable'],
                               not l['page'].startswith(('R18', 'N18')), l['page'].startswith(('F26.22-', 'F14.11a-', 'F18.19-')),
                               ctx[l['page']]['tag'] == 'nav', l['page']))
        if ls:
            dep = ctx[ls[0]['page']]
        else:
            probs.append('%s : aucun onglet n’y mène' % nom); continue
        roles = ', '.join(p['roles']) or 'sans rôle dans ce dossier'
        if p['sorte'] == 'refus-role':
            ecran = ('Onglet « %s » du dossier %s %s, vu par %s (%s) : la page dit seulement « Cette page n’est pas ouverte à votre compte. », '
                     'sans rien lire du client ; en-tête du dossier, barre des quinze onglets (« %s » allumé) et ligne du rôle gardés.'
                     % (p['onglet'], p['num'], p['client'], p['compte'], roles, p['onglet']))
            regle = 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md (rôles d’un dossier) ; ecrans.md (« Cette page n’est pas ouverte à votre compte. »)'
        elif p['sorte'] == 'mission-non-prevue':
            ecran = ('Onglet « %s » du dossier %s %s, vu par %s (%s) : « La lettre de mission de ce dossier ne prévoit pas %s. », '
                     'rien du client ne se lit ; même écran que %s, pour ce compte.' % (p['onglet'], p['num'], p['client'], p['compte'], roles,
                                                                                       O.CLE_T[p['onglet']].replace('paie', 'la paie').replace('juridique', 'le juridique').replace('conseil', 'le conseil'),
                                                                                       os.path.basename(p['modele'])[:-5]))
            regle = 'missions-du-cabinet.md l. 15'
        elif p['sorte'] == 'lien-termine':
            ecran = ('Onglet « %s » du dossier %s %s, vu par %s (%s) : le lien avec %s a pris fin le 30/11/2027, sa paie ne se lit plus ici ; '
                     'même écran que %s (onglet « Juridique »), pour l’onglet « %s ».' % (p['onglet'], p['num'], p['client'], p['compte'], roles,
                                                                                         p['client'], os.path.basename(p['modele'])[:-5], p['onglet']))
            regle = 'missions-du-cabinet.md l. 15 ; isolation-cabinets.md l. 77 (dossier marqué « lien terminé »)'
        else:
            ecran = ('Onglet « %s » du dossier %s %s, vu par %s, propriétaire du cabinet (%s) : %s ; même écran que %s, avec les données de %s.'
                     % (p['onglet'], p['num'], p['client'], p['compte'], roles,
                        'totaux du mois et état des DSN seulement, jamais une pièce ni une ligne d’un salarié' if p['onglet'] == 'Paie et DSN'
                        else 'le juridique se lit sans aucun geste', os.path.basename(p['modele'])[:-5], DONNEES.get(nom, '')))
            regle = 'missions-du-cabinet.md l. 15 (le propriétaire du cabinet sans ces rôles)'
        autres = sorted({l['page'] for l in ls[1:]})
        # cadre de la page nouvelle : une page du même compte, des mêmes rôles et du même dossier, sans fenêtre ouverte
        kp = [q for q in cle_pages[(p['compte'], tuple(p['roles']), p['num'])] if q in ctx]
        etat = re.compile(r'suspendu|non-verifie|refus|introuvable|erreur|bloque|ferme|sans-acces|double-authentification|palette|cloche|menu-compte')
        kp.sort(key=lambda q: (fen.get(q, True), bool(etat.search(q)), q != ls[0]['page'], not q.startswith(('R18', 'N18', 'N16.1', 'R16')),
                               q.startswith(('F26.22-', 'F14.11a-', 'F18.19-')), ctx[q]['tag'] == 'nav', q))
        cadre = kp[0] if kp else ls[0]['page']
        cadre_fenetre = bool(fen.get(cadre, True))
        ecrans.append({
            'id': 'W26a-%d' % k,
            'ecran': ecran,
            'page_nouvelle': nom,
            'dossier': p['dossier'],
            'sorte': p['sorte'],
            'onglet': p['onglet'],
            'depart': {'page': ls[0]['page'], 'chemin': dep['f'], 'compte': dep['compte'], 'libelle': p['onglet'], 'menu': 'contenu'},
            'raison': regle + ' ; ' + p['raison'],
            'modele': p['modele'],
            'cadre': ctx[cadre]['f'],
            'cadre_fenetre_a_retirer': cadre_fenetre,
            'roles': p['roles'],
            'client': p['client'],
            'donnees': DONNEES.get(nom),
            'modeles_vus_par_un_autre_compte': ['%s:%s' % (re.search(r'images-module-([^/]+)/', p['modele']).group(1), os.path.basename(p['modele'])[:-5])] if p['modele'] else [],
            'autres_boutons': ['%s « %s » (même compte, même dossier, même onglet)' % (a, p['onglet']) for a in autres],
        })
    # pages ajoutées à la fin (les identifiants des pages de la matrice ne bougent pas) : le fond de paie de Sarah V.
    # sans fenêtre, puis les deux fenêtres de lecture de la page de la propriétaire sur 0641
    par_nom = {e['page_nouvelle']: e for e in ecrans}
    refus = par_nom['R18.1-onglets-role-sans-acces-juridique-0702-sarah-v']
    proprio = par_nom['R18.1-onglets-proprietaire-juridique-0641-claire-d']
    fond_paie = 'images-module-18/N18.2-cabinet-dossier-sans-signataire.html'
    fond_jur = proprio['dossier'] + '/' + proprio['page_nouvelle'] + '.html'
    ajouts = [
        {'page_nouvelle': 'R18.1-onglets-paie-0702-sarah-v', 'sorte': 'contenu', 'onglet': 'Paie et DSN', 'cadre': fond_paie,
         'cadre_fenetre_a_retirer': True, 'modele': fond_paie, 'de': refus, 'libelle': 'Paie et DSN',
         'ecran': 'Onglet « Paie et DSN » du dossier 0702 Maison Ferrand, vu par Sarah V. (Gestionnaire de paie) : la paie du '
                  'dossier sans signataire, aucune fenêtre ouverte.',
         'raison': 'missions-du-cabinet.md l. 15 ; equipe-du-cabinet.md l. 27, l. 31 et l. 33'},
        {'page_nouvelle': proprio['page_nouvelle'] + '-decision', 'sorte': 'apercu', 'onglet': 'Juridique', 'cadre': fond_jur,
         'cadre_fenetre_a_retirer': False, 'modele': 'images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html',
         'de': proprio, 'libelle': 'Ouvrir la décision',
         'ecran': '« Ouvrir la décision » : la décision des associés du 25/06/2027 lue en PDF par Claire D., sans aucun geste.',
         'raison': 'missions-du-cabinet.md l. 15 et l. 34 ; equipe-du-cabinet.md l. 47'},
        {'page_nouvelle': proprio['page_nouvelle'] + '-recepisse', 'sorte': 'apercu', 'onglet': 'Juridique', 'cadre': fond_jur,
         'cadre_fenetre_a_retirer': False, 'modele': 'images-module-18/N18.3-apercu-document-juridique-depose-recepisse-depot.html',
         'de': proprio, 'libelle': 'Ouvrir le récépissé',
         'ecran': '« Ouvrir le récépissé » : le récépissé du dépôt des comptes 2026 lu par Claire D., sans aucun geste.',
         'raison': 'missions-du-cabinet.md l. 15 et l. 36 ; equipe-du-cabinet.md l. 47'},
    ]
    for a in ajouts:
        de = a.pop('de')
        lib = a.pop('libelle')
        ecrans.append(dict(a, id='W26a-%d' % (len(ecrans) + 1), dossier='images-module-18',
                           depart={'page': de['page_nouvelle'], 'chemin': de['dossier'] + '/' + de['page_nouvelle'] + '.html',
                                   'compte': de['depart']['compte'], 'libelle': lib, 'menu': 'contenu'},
                           roles=de['roles'], client=de['client'], donnees=None,
                           modeles_vus_par_un_autre_compte=['18:' + os.path.basename(a['modele'])[:-5]], autres_boutons=[]))
    lot = {'lot': 'W26a', 'ecrans': ecrans, 'pages_barre_changee': barre_changee, 'pages_bande_corrigee': sorted(set(bande_corrigee)),
           'nombres': {'pages_barre_changee': len(barre_changee), 'onglets_inseres': cpt['onglet_ajoute'],
                       'pages_bande_corrigee': len(set(bande_corrigee)), 'pages_nouvelles': len(ecrans)}}
    json.dump(lot, open(os.path.join(W, 'lots', 'W26a.json'), 'w'), ensure_ascii=False, indent=1)
    # le fichier de liens : forme de integrer.py corrigees (page, libelle, cible) ; les champs en plus sont des notes
    json.dump(liens, open(os.path.join(W, 'lots', 'W26a-liens-pages-corrigees.json'), 'w'), ensure_ascii=False, indent=1)
    print('W26a.json : %d pages nouvelles, %d barres changées, %d bandes corrigées' % (len(ecrans), len(barre_changee), len(set(bande_corrigee))))
    print('liens : %d (%s)' % (len(liens), dict(cpt)))
    print('par issue :', collections.Counter((l.get('issue'), l.get('sorte')) for l in liens if 'issue' in l))
    for p in probs:
        print('PROBLÈME :', p)


if __name__ == '__main__':
    main()

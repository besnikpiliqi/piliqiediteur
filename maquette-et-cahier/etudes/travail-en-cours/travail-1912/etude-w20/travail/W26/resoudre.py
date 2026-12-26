"""W26a : matrice compte (membre et rôle) × dossier × onglet → page qui s'ouvre.

Lit ctx.json (contexte.py) et les pages ; écrit matrice.json :
  {"faits": {dossier: {onglet: {...}}}, "cellules": [...], "pages_nouvelles": [...], "doutes": [...]}
Ordre de résolution (missions-du-cabinet.md l. 15) : rôle non permis, puis mission non prévue, puis partage refusé
(client lié seulement) ; le propriétaire du cabinet sans ces rôles à part (lecture sans geste ; paie : totaux seuls).
"""
import json, os, re, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import barres as B
import contexte as C
import matrice as M

TROIS = M.TROIS
ART = {'Paie et DSN': ('la paie', 'sa paie'), 'Juridique': ('le juridique', 'son juridique'), 'Conseil et IS': ('le conseil', None)}
# pages d'entrée de chaque onglet (partie 18), préférées aux états plus loin dans l'onglet
ACCUEIL = {'Paie et DSN': 'R18.2-paie-et-dsn', 'Juridique': 'R18.3-juridique', 'Conseil et IS': 'R18.1-conseil-et-is'}
COURT = {'Paie et DSN': 'paie', 'Juridique': 'juridique', 'Conseil et IS': 'conseil'}
CLIENT = {'0427': 'Atelier Morel', '0512': 'Hôtel des Tilleuls', '0633': 'Lebrun Mobile', '0641': 'Mobile Express',
          '0655': 'Troc Multimédia', '0702': 'Maison Ferrand', '0719': 'Boulangerie des Quais', '0731': 'Café Rivoli'}
DF = 'donnees-fixes-des-images.md'

# Faits de chaque dossier, avec leur source. mission : prevue / non / inconnue ; partage : accorde / ferme / sans-objet
# (client non lié : la condition du partage ne vaut que pour un client lié) / inconnu ; lien : lie / non-lie / termine.
FAITS = {
    '0427': {'lien': ('lie', 'R13.4-equipes-des-dossiers'),
             'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; R16.2-fiche-chef-de-mission « Paie et DSN (7 bulletins) »'),
                             'partage': ('accorde', 'pages de contenu R18.2 du dossier 0427 ; R18.1-onglets-partage-ferme-paie est un état d’exemple')},
             'Juridique': {'mission': ('prevue', 'R16.2-fiche-chef-de-mission « Juridique annuel »'),
                           'partage': ('accorde', 'pages de contenu R18.3 du dossier 0427')},
             'Conseil et IS': {'mission': ('prevue', 'N17.16-fenetre-preparer-la-lettre-de-mission-premiere-lettre (« Conseil ») ; R18.1-conseil-et-is-estimation-preparee'),
                               'partage': ('sans-objet', 'aucun partage pour le conseil')}},
    '0512': {'lien': ('lie', 'R13.4-equipes-des-dossiers'),
             'Paie et DSN': {'mission': ('inconnue', 'aucune page ne dit la paie de 0512'), 'partage': ('inconnu', '')},
             'Juridique': {'mission': ('prevue', 'R18.4 portefeuille juridique (0512)'),
                           'partage': ('accorde', 'R18.3-juridique-distribution (0512) ; R18.1-onglets-partage-ferme-juridique est un état d’exemple')},
             'Conseil et IS': {'mission': ('prevue', 'R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice'), 'partage': ('sans-objet', '')}},
    '0633': {'lien': ('lie', 'R13.4-equipes-des-dossiers'),
             'Paie et DSN': {'mission': ('non', DF + ' l. 81 ; R18.1-onglets-lettre-de-mission-sans-paie'), 'partage': ('sans-objet', '')},
             'Juridique': {'mission': ('non', 'R18.1-onglets-lettre-de-mission-sans-juridique (le portefeuille R18.4 le liste : doute)'), 'partage': ('sans-objet', '')},
             'Conseil et IS': {'mission': ('prevue', 'R18.1-conseil-et-is-dispense-du-4e-acompte'), 'partage': ('sans-objet', '')}},
    '0641': {'lien': ('lie', 'R13.4-equipes-des-dossiers'),
             'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; R18.2-paie-et-dsn-proprietaire-sans-role (0641)'),
                             'partage': ('accorde', 'R18.2-paie-et-dsn-proprietaire-sans-role (0641)')},
             'Juridique': {'mission': ('prevue', 'pages R18.3 du dossier 0641 (Marc L.)'),
                           'partage': ('accorde', 'R18.3 du dossier 0641 (Marc L.)')},
             'Conseil et IS': {'mission': ('inconnue', 'aucune page ne dit le conseil de 0641'), 'partage': ('sans-objet', '')}},
    '0655': {'lien': ('lie', 'R13.4-equipes-des-dossiers'),
             'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; R16.2-fiche-collaboratrice « Paie et DSN (2 salariés) »'),
                             'partage': ('accorde', 'pages de contenu du dossier 0655')},
             'Juridique': {'mission': ('inconnue', 'la fiche R16.2-fiche-collaboratrice ne le nomme pas ; le portefeuille R18.4 le liste'), 'partage': ('inconnu', '')},
             'Conseil et IS': {'mission': ('inconnue', 'aucune page ne dit le conseil de 0655'), 'partage': ('sans-objet', '')}},
    '0702': {'lien': ('lie', 'E3.11-dossier-fiche-fiscalite-reglages-de-la-societe'),
             'Paie et DSN': {'mission': ('prevue', DF + ' l. 81 ; E3.11 « Paie et DSN (6 salariés) »'),
                             'partage': ('accorde', 'E3.11 « Lien avec le client » : Paie')},
             'Juridique': {'mission': ('prevue', 'E3.11 « Juridique annuel »'),
                           'partage': ('accorde', 'E3.11 « Lien avec le client » : Juridique')},
             'Conseil et IS': {'mission': ('non', 'R18.1-onglets-lettre-de-mission-sans-conseil'), 'partage': ('sans-objet', '')}},
    '0719': {'lien': ('non-lie', 'R13.4 « invitation envoyée » ; R18.1-conseil-et-is-dossier-non-lie'),
             'Paie et DSN': {'mission': ('inconnue', 'aucune page'), 'partage': ('sans-objet', 'client non lié')},
             'Juridique': {'mission': ('inconnue', 'aucune page'), 'partage': ('sans-objet', 'client non lié')},
             'Conseil et IS': {'mission': ('prevue', 'R18.1-conseil-et-is-dossier-non-lie'), 'partage': ('sans-objet', '')}},
    '0731': {'lien': ('termine', 'R18.1-onglets-lien-termine (« a pris fin le 30/11/2027 »)'),
             'Paie et DSN': {'mission': ('inconnue', 'aucune page'), 'partage': ('termine', 'R18.1-onglets-lien-termine')},
             'Juridique': {'mission': ('inconnue', 'R18.1-onglets-lien-termine ne dit pas la mission'), 'partage': ('termine', 'R18.1-onglets-lien-termine')},
             'Conseil et IS': {'mission': ('inconnue', 'aucune page'), 'partage': ('sans-objet', 'la comptabilité reste celle du dossier du cabinet')}},
}

# Modèle de chaque sorte de page de refus
MODELES = {
    'refus-role': 'images-module-14/R14.2-role-sans-acces.html',
    ('mission-non-prevue', 'Paie et DSN'): 'images-module-18/R18.1-onglets-lettre-de-mission-sans-paie.html',
    ('mission-non-prevue', 'Juridique'): 'images-module-18/R18.1-onglets-lettre-de-mission-sans-juridique.html',
    ('mission-non-prevue', 'Conseil et IS'): 'images-module-18/R18.1-onglets-lettre-de-mission-sans-conseil.html',
    ('partage-refuse', 'Paie et DSN'): 'images-module-18/R18.1-onglets-partage-ferme-paie.html',
    ('partage-refuse', 'Juridique'): 'images-module-18/R18.1-onglets-partage-ferme-juridique.html',
    'lien-termine': 'images-module-18/R18.1-onglets-lien-termine.html',
    ('proprietaire', 'Paie et DSN'): 'images-module-18/R18.2-paie-et-dsn-proprietaire-sans-role.html',
}


# cellules dont la cible est une page du lot dessinée après le relevé (ctx.json ne la connaît pas)
IMPOSEES = {('Sarah V.', ('Gestionnaire de paie',), '0702', 'Paie et DSN'): '18:R18.1-onglets-paie-0702-sarah-v'}


def a_fenetre(y):
    """La page montre une fenêtre ouverte."""
    return 'class="voile' in open(os.path.join(B.EC, y['f']), encoding='utf-8').read()


def autre_etat(y):
    """La page montre l'état d'un autre cas (société suspendue, lien, signataire)."""
    return bool(re.search(r'suspendu|lien-insuffisant|lien-termine', y['page']))


def nom_page(p):
    return os.path.basename(p)[:-5]


def etat_texte(t):
    if 'n’est pas ouverte à votre compte' in t or "n'est pas ouverte à votre compte" in t:
        return 'refus-role'
    if 'lettre de mission de ce dossier ne prévoit pas' in t:
        return 'mission-non-prevue'
    if re.search(r'ne partage pas (sa|son) ', t):
        return 'partage-refuse'
    if 'a pris fin le' in t and 'ne se lit plus ici' in t:
        return 'lien-termine'
    if 'Page introuvable' in t:
        return 'introuvable'
    if 'Totaux du mois et état des DSN seulement' in t:
        return 'proprietaire'
    return 'contenu'


def charger():
    ctx = json.load(open(os.path.join(ICI, 'ctx.json')))
    cab = [x for x in ctx if x['barre'] == 'cabinet' and not x['depart']]
    for x in cab:
        x['personne'] = M.personne(x['compte'])
        x['num'] = M.num(x['dossier'])
        x['roles_aff'], x['roles_src'] = M.roles_de(x)
        x['page'] = nom_page(x['f'])
        x['etat'] = None
        if x['actif'] and x['actif'][0] in TROIS:
            t = C.contexte(os.path.join(B.EC, x['f']))['texte']
            x['etat'] = etat_texte(t)
            x['avec_gestes'] = bool(re.search(r'<button class="btn', open(os.path.join(B.EC, x['f']), encoding='utf-8').read().split('<main', 1)[-1]))
    return cab


def issue(onglet, personne, roles, d):
    """(issue, raison) : refus-role, mission-non-prevue, partage-refuse, lien-termine, proprietaire, contenu, inconnu-*."""
    proprio = personne == 'Claire D.'
    lec = M.lecture(onglet, roles, proprio)
    if lec == 'refus-role':
        return 'refus-role', 'rôle %s : « %s » ne s’ouvre qu’à %s (missions-du-cabinet.md l. 15)' % (
            ' et '.join(roles) or 'aucun', onglet,
            {'Paie et DSN': 'gestionnaire de paie et signataire', 'Juridique': 'juriste et signataire',
             'Conseil et IS': 'signataire, chef de mission, collaborateur comptable et assistant'}[onglet])
    f = FAITS.get(d)
    if not f:
        return 'inconnu-dossier', 'dossier %s hors de R13.4' % d
    mi, ms = f[onglet]['mission']
    if mi == 'non':
        return 'mission-non-prevue', ms
    pa, ps = f[onglet]['partage']
    if pa == 'termine':
        return 'lien-termine', ps
    if pa == 'ferme':
        return 'partage-refuse', ps
    base = 'proprietaire' if lec == 'proprietaire' else 'contenu'
    if mi == 'inconnue' or pa == 'inconnu':
        return base, 'mission ou partage inconnu (%s) : page la plus proche, doute' % ms
    return base, '%s ; %s' % (ms, ps)


def main():
    cab = charger()
    pages_onglet = collections.defaultdict(list)   # (onglet) -> pages où il est allumé
    for x in cab:
        if x['etat']:
            pages_onglet[x['actif'][0]].append(x)
    cles = collections.OrderedDict()
    for x in cab:
        k = (x['personne'], x['roles_aff'], x['num'])
        cles.setdefault(k, {'pages': [], 'a_changer': []})
        cles[k]['pages'].append(x['page'])
        if x['manque']:
            cles[k]['a_changer'].append(x['page'])
    cellules, nouvelles, doutes = [], collections.OrderedDict(), []
    for (pers, roles, d), v in cles.items():
        for o in TROIS:
            iss, raison = issue(o, pers, roles, d)
            cand = [y for y in pages_onglet[o] if y['etat'] == iss]
            if iss == 'proprietaire' and o != 'Paie et DSN':
                # lecture sans geste : une page du même dossier sans bouton d'action, sinon à dessiner
                cand = [y for y in pages_onglet[o] if y['etat'] == 'contenu' and y['personne'] == pers and not y.get('avec_gestes')]
            # un onglet n'ouvre jamais une page à fenêtre ouverte ni l'état d'un autre cas
            cand = [y for y in cand if not a_fenetre(y) and (iss == 'lien-termine' or not autre_etat(y))]
            exact = [y for y in cand if y['personne'] == pers and y['num'] == d and tuple(y['roles_aff']) == tuple(roles)]
            exact.sort(key=lambda y: (bool(y['dialog']), not y['cliquable'], y['page']))
            cible, sorte, autre = None, None, False
            if exact:
                cible, sorte = exact[0], 'existante'
            elif iss in ('contenu',):
                # « Autre exemple » : même écran, même compte autre dossier, puis autre compte du cabinet même dossier
                pres = [y for y in cand if y['personne'] == pers and y['num'] == d]
                pres += [y for y in cand if y['personne'] == pers and y['num'] != d]
                pres += [y for y in cand if y['num'] == d and y['personne'] != pers]
                pres += [y for y in cand if y not in pres]
                lus = [y for y in pres if M.lecture(o, y['roles_aff'], y['personne'] == 'Claire D.') == 'lit']
                pres = lus or pres
                nonlie = FAITS.get(d, {}).get('lien', ('lie',))[0] != 'lie'
                pres.sort(key=lambda y: (y['personne'] != pers,
                                         (FAITS.get(y['num'], {}).get('lien', ('lie',))[0] != 'lie') != nonlie,
                                         y['num'] != d, not y['page'].startswith(ACCUEIL[o]), bool(y['dialog']),
                                         y['page'].startswith(('F26.22-', 'F14.11a-')), not y['cliquable'], y['page']))
                if pres:
                    cible, sorte, autre = pres[0], 'autre-exemple', True
            elif iss == 'refus-role' or iss in ('mission-non-prevue', 'partage-refuse', 'lien-termine', 'proprietaire'):
                pass
            impose = IMPOSEES.get((pers, roles, d, o))
            if cible is None and impose is None and iss not in ('contenu', 'inconnu-dossier'):
                nom = 'R18.1-onglets-%s-%s-%s-%s' % (
                    {'refus-role': 'role-sans-acces', 'mission-non-prevue': 'sans-mission', 'partage-refuse': 'partage-ferme',
                     'lien-termine': 'lien-termine', 'proprietaire': 'proprietaire'}[iss],
                    COURT[o], d, re.sub(r'[^a-z]+', '-', pers.lower().replace('è', 'e').replace('é', 'e')).strip('-'))
                if iss == 'refus-role':
                    autres_roles = [r2 for (p2, r2, d2) in cles if p2 == pers and d2 == d and r2 != roles]
                    if autres_roles:
                        nom += '-' + re.sub(r'[^a-z]+', '-', '-'.join(roles).lower().replace('é', 'e')).strip('-')
                modele = MODELES.get(iss) or MODELES.get((iss, o))
                if iss == 'proprietaire' and o != 'Paie et DSN':
                    jur = [y for y in pages_onglet[o] if y['etat'] == 'contenu' and y['num'] == d]
                    jur.sort(key=lambda y: (not y['page'].startswith(ACCUEIL[o]), bool(y['dialog']), y['page']))
                    modele = jur[0]['f'] if jur else None
                    if modele is None:
                        jur = [y for y in pages_onglet[o] if y['etat'] == 'contenu']
                        jur.sort(key=lambda y: (y['num'] != d, bool(y['dialog']), y['page']))
                        modele = jur[0]['f'] if jur else None
                nouvelles.setdefault(nom, {'page_nouvelle': nom, 'dossier': 'images-module-18', 'sorte': iss, 'onglet': o,
                                           'compte': pers, 'roles': list(roles), 'num': d, 'client': CLIENT.get(d),
                                           'modele': modele, 'raison': raison, 'depart': v['a_changer'][0] if v['a_changer'] else v['pages'][0],
                                           'cles_depart': []})
                nouvelles[nom]['cles_depart'].extend(v['a_changer'])
                cible_nom, sorte = '18:' + nom, 'nouvelle'
            else:
                cible_nom = None
                if cible is not None:
                    nn = cible['cliquable'][0][0] if cible['cliquable'] else re.search(r'images-module-([^/]+)/', cible['f']).group(1)
                    cible_nom = '%s:%s' % (nn, cible['page'])
            if impose:
                cible_nom, sorte, autre = impose, 'existante', False
            if iss.startswith('inconnu') or (cible_nom is None):
                doutes.append('%s %s %s « %s » : aucune page (%s)' % (pers, '/'.join(roles), d, o, raison))
            if 'doute' in raison:
                doutes.append('%s %s %s « %s » : %s → %s' % (pers, '/'.join(roles), d, o, raison, cible_nom))
            cellules.append({'compte': pers, 'roles': list(roles), 'dossier': d, 'onglet': o, 'issue': iss, 'raison': raison,
                             'cible': cible_nom, 'sorte': sorte, 'autre_exemple': autre,
                             'pages_barre': v['pages'], 'pages_a_changer': v['a_changer']})
    out = {'faits': FAITS, 'cellules': cellules, 'pages_nouvelles': list(nouvelles.values()), 'doutes': doutes}
    json.dump(out, open(os.path.join(ICI, 'matrice.json'), 'w'), ensure_ascii=False, indent=1)
    c = collections.Counter((x['issue'], x['sorte']) for x in cellules)
    print('cellules', len(cellules), 'clés', len(cles))
    for k, n in sorted(c.items(), key=lambda kv: str(kv[0])):
        print('  ', k, n)
    print('pages nouvelles', len(nouvelles), collections.Counter(p['sorte'] for p in nouvelles.values()))
    for p in nouvelles.values():
        print('   ', p['page_nouvelle'], '|', p['roles'], '| modèle', p['modele'] and os.path.basename(p['modele']), '|', len(p['cles_depart']))
    print('doutes', len(doutes))
    for d in doutes:
        print('   ', d)


if __name__ == '__main__':
    main()

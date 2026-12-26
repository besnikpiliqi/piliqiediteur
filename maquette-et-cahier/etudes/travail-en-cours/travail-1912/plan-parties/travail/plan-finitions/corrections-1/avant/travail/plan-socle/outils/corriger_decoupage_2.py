"""Corrections du découpage après la vérification 1 du socle (travail/plan-socle/verification-1.md) :
- N4 : commun/tables-de-la-base partagé en deux ; commun/securite-de-la-base prend les lignes de tables-de-la-base.md
  à partir de « ## Sécurité au niveau des lignes » (ligne 116 au commit 84734c3d) ; chaque partie qui nomme le premier
  nomme aussi le second ;
- N10 : lots du registre ajoutés aux lots de leur partie propriétaire ; actions_traitees_de_la_societe retirée de
  commun/demandes-repetees et mise dans tables_retirees, avec la règle qui la retire.
Usage : python3 -I corriger_decoupage_2.py ; écrit decoupage/*.json en place (copies dans retires/plan-socle)."""
import glob
import json

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SEC = 'commun/securite-de-la-base'
TDB = 'commun/tables-de-la-base'
DEBUT_SEC = 116
LOTS = {'societe/fonctions-et-options': 'L21', 'etablissement/avoirs': 'L24', 'etablissement/clients': 'L80',
        'societe/identite': 'L34'}
RETIREE = 'actions_traitees_de_la_societe'
RAISON = ("tables-de-la-base.md:65 : le jeton d'une demande répétée « porte l'unicité (etablissement_id, jeton) ou "
          "(societe_id, jeton) de la table qui garde la demande » ; une seule table, actions_traitees (niveau Société et "
          "établissement, unicité (societe_id, jeton)), garde les jetons de la société et de ses établissements "
          "(commun/tables-de-la-base, annexe 2, EnregistrerJeton) : la table de la société seule se retire")
vus = {'sec_proposes': 0, 'regles': 0, 'communs': 0, 'lots': set(), 'retiree': 0}
for f in sorted(glob.glob(f'{P}/decoupage/*.json')):
    d = json.load(open(f, encoding='utf-8'))
    # N4 : le commun proposé
    cp = d.get('communs_proposes', [])
    for c in cp:
        if c['id'] == TDB:
            c['sujet'] = ('Tables de la base : fiche de création de chaque table, niveaux, clés composées, unicités, '
                          'colonnes et contraintes de contrôle, index')
            c['taille_estimee'] = 18527
    if any(c['id'] == TDB for c in cp) and not any(c['id'] == SEC for c in cp):
        k = next(i for i, c in enumerate(cp) if c['id'] == TDB)
        cp.insert(k + 1, {'id': SEC, 'sujet': ('Sécurité de la base : sécurité au niveau des lignes, rôles et droits de la '
                                               'base, déclencheurs, création des tables, tests de chaque table, modèles, '
                                               'tables de l\'abonnement'),
                          'vient_de': [], 'paths': ['app/**', 'config/database.php', 'database/**', 'tests/**'],
                          'taille_estimee': 19540})
        vus['sec_proposes'] += 1
    # N4 : les lignes de règles
    for r in d.get('regles', []):
        if r['partie'] == TDB and r['id'].startswith('tables-de-la-base.md:') and int(r['id'].split(':')[1]) >= DEBUT_SEC:
            r['partie'] = SEC
            vus['regles'] += 1
    # N4 : chaque partie qui suit le premier suit le second ; N10 : lots et table
    for p in d.get('parties', []):
        cs = p.get('communs', [])
        if TDB in cs and SEC not in cs:
            cs.insert(cs.index(TDB) + 1, SEC)
            vus['communs'] += 1
        if p['id'] in LOTS and LOTS[p['id']] not in p['lots']:
            p['lots'].append(LOTS[p['id']])
            vus['lots'].add(p['id'])
        if p['id'] == 'commun/demandes-repetees' and RETIREE in p.get('tables', []):
            p['tables'].remove(RETIREE)
            p['paths'] = [x for x in p['paths'] if RETIREE not in x]
            avant = ('actions_traitees (jetons d’un établissement, L08), actions_traitees_de_la_societe (jetons de '
                     'l’espace de la société, L34) et actions_traitees_editeur')
            assert p['description'].count(avant) == 1, p['description']
            p['description'] = p['description'].replace(avant, 'actions_traitees (jetons de la société et de ses '
                                                        'établissements, L08) et actions_traitees_editeur')
            assert RETIREE not in p['description'], p['description']
            p['lots'] = [x for x in p['lots'] if x != 'L34']
            d.setdefault('tables_retirees', []).append({'table': RETIREE, 'raison': RAISON})
            vus['retiree'] += 1
    for x in d.get('tables_retirees', []):
        if x['table'] == RETIREE:
            x['raison'] = RAISON
    with open(f, 'w', encoding='utf-8') as o:
        json.dump(d, o, ensure_ascii=False, indent=1)
        o.write('\n')
print(vus)

"""Écrit etude-abonnements/plan.md depuis plan.json (même contenu, lisible). Usage : python3 -I faire_plan_md.py"""
import json
import re
import subprocess
import sys

ICI = '/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/'
P = json.load(open(ICI + 'plan.json', encoding='utf-8'))
_r = subprocess.run([sys.executable, '-I', ICI + 'verif/essai-plan.py'], capture_output=True, text=True)
_m = re.search(r'(\d+) pages, (\d+) textes lus, (\d+) problèmes', _r.stdout)
ESSAI = '%s pages, %s textes, %s problème' % _m.groups() if _m else 'essai non lu'
o = []
w = o.append
nb_nv = len(P['nouveaux_ecrans'])
nb_seule = sum(1 for xs in P['lots'].values() for x in xs if any('aucun texte ne change' in c['texte'] for c in x['changements']))
w('# Plan des écrans d’abonnement : lots AB1 à AB4 (quatre formules)')
w('')
w('Remplace les lots W4 et W5 de etude-w/plan.json. W1, W1b, W2, W3, W6 et le plan des caisses (lots K) ne changent pas.')
w('')
w('**AB4 vient après W3.** « Demander un devis » de SP8 (AB4) ouvre « Écrire à l’éditeur », sujet « Devis pour 500 factures ou plus », '
  'que W3 ajoute avec SP10-aide-et-contact : AB4 ne se dessine qu’une fois W3 fait, et sa porte se lance sur un commit où W3 est fait.')
w('')
w('- Base : ' + P['base'] + '.')
w('- Règles : ' + P['legende_des_regles'] + '.')
w('- %d pages : %d pages existantes (textes changés, palette seule ou galerie) et %d écrans nouveaux ; %d changements distincts ; montants vérifiés par '
  'scripts/montants_plan.py (29 montants, 0 faute) ; chaque texte d’avant cherché à l’écran de sa page au commit c88b3302 '
  '(scripts/faire_plan.py : %d paires, 0 faute).' % (P['nombre_de_pages'], P['nombre_de_pages'] - nb_nv, nb_nv, len(P['changements']),
                                                      P['paires_verifiees']))
w('- Ordre : ' + ' → '.join(P['ordre_des_lots']) + '. AB4 vient après W3 (« Écrire à l’éditeur », SP10).')
w('- Palette : les 108 pages de etude-v/passe-c/mesure/abonnements-exclus.txt (pages d’abonnement hors de la passe C, restées au commit '
  'c88b3302, qui prennent la palette à leur redessin) sont toutes dans ce plan, sauf les deux originaux E24.9 de la maquette unique, '
  'gardés tels quels (pages relues ; leurs pages à part, créées en AB4, ont la palette) ; sur chacune, le dessinateur pose ses '
  'changements, puis la passe C (etude-v/passe-c/palette_c.py, essai sur la page, et sa ligne de bande ligne_de() à la fin) ; %d n’ont '
  'aucun texte à changer (« palette seule »). Les autres pages du plan disent leur cas dans leur façon : trois pages de la passe C, déjà '
  'en place (N25.16-avoir-de-piliqi, N25.16-virement-recu, la page à part de E25.3), trois pages du lot V5 (pages à part de E24.5) '
  'et SP1, SP8, sans palette à poser.' % nb_seule)
w('- Montants du plan des caisses (lots K1 à K7, aucune page commune) : aucune page de ce plan ne montre la TVA de novembre 2027 de SAS '
  'Mobile Express (CA3 de novembre : 17 018 € à payer, plan des caisses), le solde de la banque au 30/11/2027 (198 490,13 €) ni le 512 '
  '(220 628,23 € D au 03/12/2027) ; la seule TVA montrée est l’estimation de décembre 2027, 1 257,78 €, au fond du tableau de bord de '
  'cinq pages (1d E24.4-menu, N24.8 ×4), que le plan des caisses ne change pas. Une page qui les montrerait prendrait ses montants.')
w('- Façons : « claude » à sa place ; « copie » refaite par script depuis sa source ; « part » page à part existante de images-module-1d '
  '(l’original, écran de la maquette gardé tel quel, ne change pas) ; « part-a-creer » ; « cabinet » (espace du cabinet modernisé) ; '
  '« nouveau ».')
w('- Ligne de bande : chaque changement ajoute à la fin de la bande la ligne donnée sous lui (« bande · … »), les lignes d’avant gardées '
  'telles quelles et dans l’ordre. La ligne Q24.1 d’avant reste ; une ligne nouvelle dit Q24.1 close.')
w('- Porte : verif/porte-lot-ab.py, copie de etude-v/verif/porte-lot-v.py, lit ce plan (plan, dossier de sortie et lots AB<n> changés ; '
  'façon « nouveau » : page absente de la base, bande qui commence par « Nouvel écran » ; « part-a-creer » lue comme « part » ; source '
  'd’une copie lue dans « copie identique de … »). Elle se lance avec --base <commit d’avant AB1>, celui où W3 est fait : les pages de '
  'ce plan y sont encore celles de c88b3302 (aucune n’est dans la passe C ni dans les lots K ou W ; verif/essai-plan.py base <commit> '
  'le vérifie) ; pour AB1, avec --avant <résultats de la porte de W3>. Elle n’a pas été lancée par l’étude : elle lance '
  'controles/tout.py, qui écrit sous R/controles/. ' + P['site_public'] + '.')
w('- ' + P['releve_hors_plan'] + '.')
w('- Chaque lot écrit images-module-1d/LISEZMOI-ECH-AB<n>.md, d’en-tête « | Dossier | Page | Compte | Façon | Ce qui change | Règles | », '
  'une ligne par page, comme les lots du plan V.')
w('- Avant les lots : verif/essai-plan.py lit ce plan comme la porte et cherche chaque texte d’avant à l’écran de sa page au commit '
  'c88b3302 (%s) ; après un lot : verif/essai-plan.py apres <dossier en-cours>, qui vérifie aussi SP1 et SP8.' % ESSAI)
w('')
w('## Lots')
w('')
w('| Lot | Pages | Nouvelles | Ce qu’il dessine |')
w('|---|---|---|---|')
for k, xs in P['lots'].items():
    w('| %s | %d | %d | %s |' % (k, len(xs), sum(1 for x in xs if x['facon'] == 'nouveau'), P['titres_des_lots'][k]))
w('')
for k, xs in P['lots'].items():
    w('## %s · %s' % (k, P['titres_des_lots'][k]))
    w('')
    for x in xs:
        w('### %s' % x['page'])
        w('')
        w('- Compte : %s' % x['compte'])
        w('- Façon : %s' % x['facon_texte'])
        if x['questions']:
            w('- Questions : %s' % ', '.join(x['questions']))
        w('- Changements, dans l’ordre (texte, règles et ligne de bande dans « Changements », plus bas) : ' + ', '.join(x['ids']))
        w('')
w('## Changements')
w('')
bandes = {}
for xs in P['lots'].values():
    for x in xs:
        for i, c in zip(x['ids'], x['changements']):
            bandes[i] = c['bande']
for c in P['changements']:
    w('- %s · %s (%d page%s)  ' % (c['id'], c['texte'], c['pages'], 's' if c['pages'] > 1 else ''))
    w('  règles : %s  ' % c['regles'])
    w('  bande · %s' % bandes[c['id']])
w('')
w('## Écrans nouveaux')
w('')
for n in P['nouveaux_ecrans']:
    w('### %s (%s)' % (n['page'], n['lot']))
    w('')
    w('- Ce qui se montre : %s ; état « %s »' % (n['ce_qui_se_montre'], n['etat']))
    w('- Départ : %s' % n['depart'])
    w('- Compte : %s' % n['compte'])
    w('- À 390 px : %s' % n['telephone'])
    w('- Règles : %s' % n['regles'])
    w('- Données : %s' % n['donnees'])
    w('- Textes :')
    for t in n['textes']:
        w('  - « %s »' % t)
    w('')
w('## Pages relues, sans changement')
w('')
for r in P['pages_relues']:
    w('- %s : %s' % (r['page'], r['raison']))
w('')
w('## À ajouter ailleurs')
w('')
w('Hors des lots AB, seule la correction de N5.13 (lot W2), qui nommait la formule Légère, reste : elle est portée dans etude-w/plan.json ; '
  'le reste à porter dans le plan W est dans a-ajouter-ailleurs.md. Les pages de QM182 à QM184 qui n’accordaient que des données '
  'd’exemple (journaux d’audit, SARL ou SAS Atelier Morel, établissements de SAS Mobile Express) sont abandonnées (19/12/2026), '
  'comme QM185 et le balayage des établissements ; il n’y a pas de lot AB5.')
w('')
for x in P['a_ajouter_ailleurs']:
    w('- %s (%s) : %s' % (x['page'], x['question'], x['changement']))
w('')
w('## Pages partagées')
w('')
w('- Avec les lots K (étude des caisses) : %s.' % (', '.join(x['page'] for x in P['pages_partagees_k']) or 'aucune'))
for x in P['pages_partagees_w']:
    w('- Avec %s : %s%s' % (x['lot_w'], x['page'], (' : ' + x['note']) if x.get('note') else ''))
w('')
w('## Ce que deviennent les 63 pages de W4 et W5')
w('')
for x in P['remplacement_de_w4_w5']:
    w('- %s (%s) : %s' % (x['page'], x['lot_w'], x['devient']))
w('')
w('## Questions touchées')
w('')
for q, v in P['questions'].items():
    if v.get('abandon', '').startswith('abandonnée'):
        w('- %s · %s : %s' % (q, v['titre'], v['abandon'][:400] + ('…' if len(v['abandon']) > 400 else '')))
        continue
    w('- %s · %s : option a, %s (pages : %s%s%s)' % (q, v['titre'], v['option_a'][:400] + ('…' if len(v['option_a']) > 400 else ''), v['pages'],
                                                   ('' if not v.get('dans_le_plan') else ' ; dans le plan : ' + v['dans_le_plan']),
                                                   ('' if not v.get('abandon') else ' ; ' + v['abandon'][:300])))
w('')
w('## Contrôles à surveiller')
w('')
for c in P['controles']:
    w('- %s (%s) : %s ; %s' % (c['sorte'], c['script'], c['quoi'], c['a_surveiller']))
open(ICI + 'plan.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('plan.md :', len('\n'.join(o)), 'caractères')

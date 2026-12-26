"""Écrit travail/ecrans-vagues/vague-a.md à partir des lots (lots/W29a.json … W29j.json, W27i.json, W29-liens.json),
de recouvrements.tsv et de la sortie de la porte. Lancer : python3 -I ecrire_vague_a.py
"""
import csv
import json
import os
import re

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
V = W + 'travail/ecrans-vagues/'
LOTS_W29 = ['W29' + x for x in 'abcdefghij']
lots = {l: json.load(open(W + 'lots/%s.json' % l, encoding='utf-8')) for l in LOTS_W29 + ['W27i']}
liens = json.load(open(W + 'lots/W29-liens.json', encoding='utf-8'))
rows = list(csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t'))
porte = open(W + 'travail/W29-proprietaire-vend/o-porte-lot-w29.txt', encoding='utf-8').read()
L = []


def a(x=''):
    L.append(x)


def viv(d):
    return [e for e in d['pages_a_corriger'] if e.get('sorte') in ('page vivante', 'index')]


def var(d):
    return [e for e in d['pages_a_corriger'] if e.get('sorte') == 'variante à corriger']


a('# Vague A : lots de dessin de W29 (le propriétaire vend d\'office) et de W27i')
a()
a("Maquette : commit 9e5a6807 (après W26), branche claude/sauvegarde-maquette-cahier. Règles : commit 84734c3d. Rien n'est dessiné dans ce travail : les lots disent quoi dessiner, la porte le contrôle.")
a()
a("Règle des vagues (décision de Claude) : chaque page se redessine une seule fois, dans la vague de sa dernière dépendance. Vague A : maintenant (W29 et W27i seuls). Vague B : après le commit des règles de W30 lot 1 (carte, abonnement, « Paiement par lien », commission, place des documents). Vague C : après le commit des règles de W30 lot 2 (espace du cabinet, pages vues par un membre du cabinet ou par l'expert-comptable déclaré, W28).")
a()
a("Page vivante : la copie de images-module-1d, sinon celle de images-module-1c, sinon l'original. Une autre variante se corrige (sa propre entrée, « variante à corriger ») si son texte visible est celui de la page vivante ; sinon elle est figée et ne se touche pas. Les copies depart-* ne se touchent jamais.")
a()
a('## Nombres')
a()
a('| Lot | Objet | Pages vivantes | Variantes à corriger | Variantes figées | Pages à retirer | Boutons ôtés |')
a('|---|---|---|---|---|---|---|')
tv = tc = tf = tr = tb = 0
for l in LOTS_W29:
    d = lots[l]
    nv, nc, nf = len(viv(d)), len(var(d)), len({fg for e in viv(d) for fg in e['figees']})
    nr, nb = len(d['pages_a_retirer']), len(d.get('boutons_otes', []))
    tv, tc, tf, tr, tb = tv + nv, tc + nc, tf + nf, tr + nr, tb + nb
    a('| %s | %s | %d | %d | %d | %d | %d |' % (l, d['objet'], nv, nc, nf, nr, nb))
a('| W29, total | | %d | %d | %d | %d | %d |' % (tv, tc, tf, tr, tb))
w27 = lots['W27i']['pages_a_corriger']
w27v = [e for e in w27 if not any(e['chemin'] in r['variantes_a_corriger'] for r in rows if r['vague'] == 'A')]
a('| W27i (part de la vague A) | e-reporting par journée | %d | %d | %d | 0 | 0 |' % (len(w27v), len(w27) - len(w27v), len({fg for e in w27 for fg in e.get('figees', [])})))
a()
a("Vague A : %d pages vivantes (W29 %d, W27i %d), %d entrées de lot en tout (W29 %d, W27i %d). Les deux états A1-inscription-type-choisi et A1-inscription-type-refus passent en vague C (questions.md Q19). Les index de module comptent comme pages vivantes (ni bande ni images)." % (
    tv + len(w27v), tv, len(w27v), tv + tc + len(w27), tv + tc, len(w27)))
a()
a('## Ordre du dessin')
a()
a("1. W27i (aucune page commune avec W29 ; copies « avant » dans travail/W27/avant/W27i/).")
a("2. W29a, puis W29b (page du lien et index du module 2) ; après W29b, le coordinateur retire les deux pages L2.")
a("3. W29c (création et fiche d'un établissement, index du module 09), puis W29d (équipe, index des modules 1 et 1b) ; après W29d seulement, il retire les pages de W29c (A-creation-etape-3 ×4) et de W29d (B-cocher-je-vends, C1, C2 ×3 chacune) : les liens vers A-creation-etape-3 sont dans les index de W29d.")
a("4. W29e, W29f, W29g, W29h, W29i (N22.3 se retire après lui : aucun index ne la cite), W29j.")
a("5. Le coordinateur met à jour les documents des modules (questions.md Q27), relie la maquette cliquable (lots/W29-liens.json, boutons ôtés, nettoyage du moteur ci-dessous), puis lance la porte jusqu'à 0.")
a()
a("Chaque lot : copie « avant » de chaque page dans etude-w20/<copies_avant>/<chemin avec / remplacé par __> avant d'y toucher ; une page se dessine avec toutes les consignes de son entrée ; recapture des quatre images ; rapport dans dessin-1d/ECH-<lot>/rapport-cumule.json.")
a()
a('## Porte')
a()
a('`flock /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte.lock python3 -I /tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-lot-w29.py` : sortie dans travail/W29-proprietaire-vend/o-porte-lot-w29.txt, code 1 tant qu\'il reste un problème, une page à dessiner, une page à retirer ou un lien à relier. Empreintes des variantes figées : travail/ecrans-vagues/empreintes-w29-avant-dessin.json (questions.md Q33).')
a()
a('Passage avant le dessin :')
a()
a('```')
for l_ in porte.split('\n'):
    if l_.startswith('==') or l_.startswith('TOTAL'):
        a(l_)
a('```')
a()
bilan = open(V + 'vague-a-outils/essai/bilan-essai.txt', encoding='utf-8').read().split('\n')
a("Essai de la porte sur un dessin simulé de trois entrées (W29i-C4 menu seul, W29f-C9 texte de T3, W29d-C18 index du module 1b) : `vague-a-outils/essai/essai_porte.py`, dossier superposé et options d'essai de la porte (`--superpose`, `--avant`, `--rapports`, `--sortie`, `--empreintes`, `--absentes`), maquette intacte. Le cas juste donne 0 problème en C, D et E ; l'état après les retraits (les seize pages lues comme absentes, documents des modules justes) donne 0 en D et en F ; chaque falsification est refusée : en C, « Caisse » après « Clients », case laissée dans un aria-label, lien vers L2-lien-vente, index 1b non corrigé, bande sans nouvelle ligne « Changé », variante figée changée (deux passages : le premier note l'empreinte, le second la refuse) ; en E, image plus vieille que la page, image absente, alerte de contraste du rapport, marque de travail à l'écran ; en D, documents des modules qui nomment encore les pages retirées. Bilan (`vague-a-outils/essai/bilan-essai.txt`) :")
a()
a('```')
for l_ in bilan:
    if l_.strip():
        a(l_)
a('```')
a()
a('## Balayage indépendant du relevé')
a()
a("`vague-a-outils/balayage_independant.py` lit le HTML de chaque page de la maquette (hors copies depart-*), sans passer par le relevé : menus du propriétaire d'une entreprise où « Caisse » n'est pas en tête de « Ventes », et toute mention de « moi-même ici ». Sortie : `vague-a-outils/o-balayage-independant.txt`.")
a()
ob = open(V + 'vague-a-outils/o-balayage-independant.txt', encoding='utf-8').read()
for l_ in ob.split('\n'):
    if l_.startswith('==') or l_.startswith('Balayage'):
        a('- ' + l_.lstrip('= '))
a()
a("Deux pages manquaient au relevé de W29 (questions.md Q34) : `images-remises-p1-p2/PR1-postes-reconnus-proprietaire.html` s'ajoute en vague A au lot W29e (entrée W29e-C19) ; `site-public/SP2-ce-que-fait-piliqi.html`, en vague B, compte W29 dans `recouvrements.tsv`. Toutes les autres pages trouvées sont rangées : dans un lot de la vague A, variantes figées, pages retirées (par W29, ou par W28 pour PR6), lignes B ou C qui comptent W29, page de l'API refusée (N22.2, Q2).")
a()
a('## Lots')
for l in LOTS_W29 + ['W27i']:
    d = lots[l]
    a()
    a('### %s' % l)
    a()
    a(d['objet'])
    a()
    for e in d['pages_a_corriger']:
        so = e.get('sorte') or ('variante à corriger' if e not in w27v else 'page vivante')
        extra = ''
        if e.get('figees'):
            extra = ' ; figées : ' + ', '.join('`%s`' % x for x in e['figees'])
        a('- %s `%s` (%s)%s' % (e['id'], e['chemin'], so, extra))
    if d.get('pages_a_retirer'):
        a()
        a('Pages à retirer (avec leurs quatre images) : ' + ', '.join('`%s`' % r['chemin'] for r in d['pages_a_retirer']) + '.')
    if d.get('boutons_otes'):
        a()
        a('Boutons ôtés : ' + ' ; '.join('%s:%s « %s » (#%d)' % (b['partie'], b['page'], b['libelle'], b['index_avant']) for b in d['boutons_otes']) + '.')
    if l == 'W27i':
        a()
        a('Renvoyées à la vague C (champ `renvoyees_a_la_vague_c`, questions.md Q24) : ' + ', '.join('%s `%s`' % (e['id'], e['chemin']) for e in d.get('renvoyees_a_la_vague_c', [])) + '.')
a()
a('## Copies 1c et 1d')
a()
a("Chaque variante à corriger a sa propre entrée dans le lot de sa page vivante, avec les mêmes consignes calculées sur son propre texte ; chaque variante figée est dans le champ `figees` de sa page vivante et dans les `exclus` de son lot, avec les copies depart-* voisines. La porte note leurs empreintes et refuse tout changement.")
a()
nvar = [(l, e) for l in LOTS_W29 + ['W27i'] for e in lots[l]['pages_a_corriger'] if e.get('sorte') == 'variante à corriger' or (l == 'W27i' and e not in w27v)]
a('Variantes à corriger (%d) : ' % len(nvar) + ', '.join('`%s` (%s)' % (e['chemin'], l) for l, e in nvar) + '.')
a()
nfig = sorted({(fg, l) for l in LOTS_W29 + ['W27i'] for e in lots[l]['pages_a_corriger'] for fg in e.get('figees', [])})
a('Variantes figées (%d) : ' % len(nfig) + ', '.join('`%s` (%s)' % (fg, l) for fg, l in nfig) + '.')
a()
a('## Pages retirées et leurs liens')
a()
a("Seize fichiers se retirent, chacun avec ses quatre images : les douze que cite W29 et quatre variantes non citées des remises (questions.md Q18). Le coordinateur les retire après le dessin du lot qui porte leurs liens (ordre ci-dessus) ; la porte les compte en F tant qu'ils sont dans la maquette.")
a()
a("- Liens de la maquette cliquable vers une page retirée : `lots/W29-liens.json` (%d liens, format de W26a : page, libellé, cible « <partie>:<page> », avec la partie, l'index avant le dessin, l'ancienne cible, la décision à changer et la raison). Continuer de l'étape 2 de la création → `1:A-creation-etape-4` ; « Retour » du récapitulatif → `1:A-creation` ; « Continuer » de l'étape 4 du lien → `2:L3-lien-confirmation` ; « Retour » de la confirmation → `2:L1-lien-etablissements` (questions.md Q10)." % len(liens))
a("- Boutons qui s'ôtent avec leur bloc (champ `boutons_otes`) : « Modifier » du bloc « Votre vente » des confirmations L3 (×3, et 2b L3-lien-adresse-introuvable) et du récapitulatif A-creation-etape-4 ; l'interrupteur de B-equipe vers B-cocher-je-vends.")
a("- Index de module à récrire (entrées des lots) : images-module-1/index.html et images-module-1b/index.html (W29d), images-module-2/index.html (W29b), images-module-06/index.html (W29i), images-module-09/index.html (W29c). N22.3 n'est dans aucun index.")
a("- Nettoyage du moteur, après le dessin (section G de la porte) : clés `1:A-creation-etape-3`, `1:B-cocher-je-vends`, `1:C1-refus-caisse-ouverte`, `1:C2-refus-mot-de-passe`, `2:L2-lien-vente`, `2:L2-lien-vente-mot-de-passe` de parties/_global.json ; éléments de parties/1/decisions.json et parties/2/decisions.json dont la page est retirée ; leurs liens dans _reliure.json ; les deux règles « contenu|continuer| » des parties 08 et 2 prennent leur nouvelle cible. Les suggestions qui nomment une page retirée ne sont pas des liens (questions.md Q12).")
a("- Documents des modules : images-module-2/TEXTES.md, les LISEZMOI des modules 1, 1b, 2, 06 et 22, MODULE-1.md, le LISEZMOI et remise.json de images-remises-p1-p2 se mettent à jour quand les pages se retirent, avec les consignes de documents-a-mettre-a-jour.md (questions.md Q27) ; la porte le contrôle (section D).")
a()
for v_, titre in (('B', 'Ce qui reste pour la vague B (après le commit des règles de W30 lot 1)'), ('C', 'Ce qui reste pour la vague C (après le commit des règles de W30 lot 2)')):
    rr = [r for r in rows if r['vague'] == v_]
    nv = sum(len([x for x in r['variantes_a_corriger'].split(';') if x.strip()]) for r in rr)
    nf = sum(len([x for x in r['variantes_figees'].split(';') if x.strip()]) for r in rr)
    a('## %s' % titre)
    a()
    a('%d pages vivantes, %d variantes à corriger, %d variantes figées (recouvrements.tsv). Chaque page y prend aussi le changement de W29 ou de W27i qui la touche.' % (len(rr), nv, nf))
    a()
    for r in sorted(rr, key=lambda r: (r['lots'], r['page_vivante'])):
        var_ = [x.strip() for x in r['variantes_a_corriger'].split(';') if x.strip()]
        a('- `%s` (%s)%s' % (r['page_vivante'], r['lots'], (' ; variantes : ' + ', '.join('`%s`' % x for x in var_)) if var_ else ''))
    if v_ == 'C':
        a()
        rv = lots['W27i'].get('renvoyees_a_la_vague_c', [])
        viv_c = {r['page_vivante'] for r in rr}
        a('Parmi elles, les %d entrées de W27i renvoyées à la vague C (%d pages vivantes et %d variantes de ces lignes, déjà comptées ci-dessus) : ' % (
            len(rv), len([e for e in rv if e['chemin'] in viv_c]), len([e for e in rv if e['chemin'] not in viv_c])) + ', '.join('%s `%s`' % (e['id'], e['chemin']) for e in rv) + '.')
    a()
a('## Décisions de Claude (questions.md)')
a()
q = open(V + 'questions.md', encoding='utf-8').read()
for num, titre in re.findall(r'^## (Q\d+)\. (.*)$', q, re.M):
    if int(num[1:]) >= 19:
        a('- %s. %s (décision de Claude, option recommandée).' % (num, titre))
a()
titres = dict(re.findall(r'^## (Q\d+)\. (.*)$', q, re.M))
a("Décisions déjà écrites qui servent ici : " + " ; ".join("%s. %s" % (k, titres[k]) for k in ("Q1", "Q2", "Q4", "Q6", "Q7", "Q8", "Q9", "Q10", "Q12", "Q13", "Q18")) + ".")
open(V + 'vague-a.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('vague-a.md : %d lignes' % len(L))

"""Ajoute à la fin de etude-w/plan.md la section des lots W7 et W8 (19/12/2026), tirée de etude-w/plan.json.

Se relance sans dommage : la section se remplace, de son titre à la fin du fichier ; plan.avant-w7.md garde le plan.md d'avant.
Usage : python3 -I ecrire_plan_md_w7.py
"""
import json
import os
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import w7_questions as Q  # noqa: E402
import w7_spec as S  # noqa: E402

R = '/tmp/claude-0/s/776445562285/scratchpad/'
W = R + 'etude-w/'
TITRE = '## Lots W7 et W8 (19/12/2026) : Stripe Connect et régime micro'
PLAN = json.load(open(W + 'plan.json', encoding='utf-8'))
VERIF = 'flock /tmp/claude-0/s/776445562285/scratchpad/etude-v/verif/porte.lock python3 -I ' + W + 'verif/porte-lot-w.py'
AVANT_C = R + 'controles/resultats/porte-C'


def compte_facons(xs):
    n = {}
    for x in xs:
        n[x['facon']] = n.get(x['facon'], 0) + 1
    return n


def main():
    if not os.path.exists(W + 'plan.avant-w7.md'):
        shutil.copyfile(W + 'plan.md', W + 'plan.avant-w7.md')
    texte = open(W + 'plan.md', encoding='utf-8').read()
    if TITRE in texte:
        texte = texte[:texte.index(TITRE)].rstrip('\n') + '\n'
    w7, w8 = PLAN['lots']['W7'], PLAN['lots']['W8']
    f7, f8 = compte_facons(w7), compte_facons(w8)
    nouveaux = [x for x in w7 + w8 if x['facon'] == 'nouveau']
    existants = [x for x in w7 + w8 if x['facon'] != 'nouveau']
    ids = sorted({i for x in w7 + w8 for i in x['ids']})
    o = ['', TITRE, '',
         'Décisions de l’éditeur du 19/12/2026 : S257 et S258, chaque société connecte son propre compte Stripe par Stripe Connect '
         '(OAuth des comptes Standard), sans jamais coller de clé ; S067, tant qu’une entreprise individuelle est au régime micro, '
         'PILIQI ne tient que son livre des recettes et son registre des achats, et dès qu’un régime réel s’applique, il suit ce '
         'régime. Règles en vigueur : `consolidation/nouveau/` (elles priment sur `.claude/rules/`), surtout '
         '`integrations-et-paiement-en-ligne.md`, « Le compte Stripe (décision » et les lignes qui la suivent, et `comptabilite.md`, '
         '« Régime micro et régime réel d\'une entreprise individuelle » et les lignes « Régime micro, … » et « Régime réel, … ». '
         'Chaque changement cite sa règle par son fichier et le début de sa ligne, jamais par un numéro de ligne '
         '(`scripts/w7_citations.py` les vérifie toutes).', '',
         'Base des deux lots : le commit **150ac2d5** de la maquette (les lots W1 à W6 et AB y sont dessinés) ; la porte et les essais '
         'se lancent avec `--base 150ac2d5`. Le plan se refait par `scripts/faire_plan_w7.py` depuis `plan.avant-w7.json` (le plan '
         'd’avant, jamais changé) et `scripts/w7_spec.py` (les pages et leurs changements) ; `scripts/w7_questions.py` donne les '
         'questions et les pages relues.', '',
         '| Lot | Pages | Pages existantes changées | Écrans nouveaux | dont copies recopiées par script | dont galeries |',
         '|---|---|---|---|---|---|',
         '| W7 | %d | %d | %d | %d | %d |' % (len(w7), len(w7) - f7.get('nouveau', 0), f7.get('nouveau', 0), f7.get('copie', 0),
                                              f7.get('galerie', 0)),
         '| W8 | %d | %d | %d | %d | %d |' % (len(w8), len(w8) - f8.get('nouveau', 0), f8.get('nouveau', 0), f8.get('copie', 0),
                                              f8.get('galerie', 0)),
         '| Total | %d | %d | %d | %d | %d |' % (len(w7) + len(w8), len(existants), len(nouveaux), f7.get('copie', 0) + f8.get('copie', 0),
                                                 f7.get('galerie', 0) + f8.get('galerie', 0)),
         '', 'Changements %s à %s (%d), points S257 (Stripe Connect) et S067 (régime micro) ; questions QM210 à QM222 (texte entier '
         'dans `questions-w7.txt`) ; données fixes proposées dans `donnees-fixes-w7.md` ; %d pages retirées, ni dessinées ni '
         'supprimées.' % (ids[0], ids[-1], len(ids), len(PLAN['pages_retirees'])), '',
         '### Ordre du dessin', '',
         '1. Lot W7, puis lot W8 (les écrans nouveaux de W8 partent de pages changées par W7 : N23.1-compte-coupe, N23.8, EM23.3).',
         '2. Dans W7 : d’abord écrire les deux lignes « Pages retirées » ci-dessous (sans elles, les pages retirées restent suivies par '
         '`controles/pages.py`) ; puis les pages de Claude, puis les pages à part ; les huit copies se refont à la fin, quand leurs '
         'sources sont finies : `python3 -I %sscripts/copies_w.py W7 --base 150ac2d5` (`--essai` d’abord) ; puis la ligne '
         '« Stripe Connect » de `donnees-fixes-w7.md`, à la fin de `donnees-fixes-des-images.md`.' % W,
         '3. Dans W8 : les écrans du paiement en ligne ; la page à part E3.1 avant N3.12 (N3.12 part d’elle, prise après son '
         'changement) ; les écrans du régime micro ; les trois galeries en dernier ; puis les lignes du lot W8 de '
         '`donnees-fixes-w7.md`.', '',
         '### Pages retirées (lot W7)', '',
         'Le compte propre d’un établissement se connecte, se coupe et se reconnecte dans « Intégrations » de l’espace de la société '
         '(QM210) ; la page « Paiement en ligne » d’un établissement ne lit que l’état du compte (QM211, QM212) ; Stripe ne donne pas '
         'le SIREN (QM216). Ces pages restent dans leur dossier : une ligne de LISEZMOI les écarte, comme au plan U. Lignes à écrire, '
         'telles quelles, chacune **en colonne 0** (controles/pages.py ne lit qu’une ligne qui commence par « - Pages retirées », '
         'sans espace devant ; une ligne décalée laisse les vingt pages suivies, sans rien dire) :', '']
    for lz in PLAN['lignes_lisezmoi_pages_retirees']:
        o += ['Dans `%s`, à la fin :' % lz['fichier'], '', '```text', lz['ligne'], '```', '']
    o += ['Pages : ' + ', '.join('`%s`' % p for p in PLAN['pages_retirees']) + '.', '']
    for lot in ('W7', 'W8'):
        o += ['### %s · %s' % (lot, PLAN['titres_des_lots'][lot]), '']
        for x in PLAN['lots'][lot]:
            o.append('- **`%s`** · %s · %s' % (x['page'], x['compte'], x['facon_texte']))
            for ch in x['changements']:
                o.append('  - ' + ch['bande'])
        o.append('')
    o += ['### Écrans nouveaux : ce qui se montre et données fixes', '',
          '| Page | Départ | État | Ce qui se montre | Téléphone | Données |', '|---|---|---|---|---|---|']
    for n in S.NOUVEAUX:
        o.append('| `%s` | `%s` | %s | %s | %s | %s |' % (n['page'], n['depart'], n['etat'], n['ce_qui_se_montre'], n['telephone'],
                                                         n['donnees']))
    o += ['', '### Questions', '', '| Question | Option a (décision de Claude, option recommandée, appliquée par le plan) |',
          '|---|---|']
    for num, q in Q.QUESTIONS.items():
        o.append('| %s · %s | %s |' % (num, q['titre'], q['option_a']))
    o += ['', '### Pages relues, qui ne changent pas', '']
    for pr in Q.PAGES_RELUES:
        o.append('- `%s` : %s' % (pr['page'], pr['raison']))
    o += ['', '### Contrôles à surveiller sur les pages de W7 et W8', '', '| Contrôle | Script | Quoi | À surveiller |', '|---|---|---|---|']
    for c in Q.CONTROLES_W7:
        o.append('| %s | %s | %s | %s |' % (c['sorte'], c['script'], c['quoi'], c['a_surveiller']))
    o += ['', '### Doutes', ''] + ['- ' + d for d in Q.DOUTES_W7]
    o += ['', '### Outils changés pour W7 et W8 (sans rien changer pour les lots d’avant)', '',
          '- `verif/essai-plan-w.py` : option `--lots W7,W8`, qui ne lit que ces lots (sans elle, tous ; les lots W1 à W6, dessinés au '
          'commit 150ac2d5, ne se relisent qu’au commit 7464d804). Copie d’avant : `verif/essai-plan-w.avant-w7.py`.',
          '- `verif/porte-lot-w.py` : façon « galerie », comme `etude-abonnements/verif/porte-lot-ab.py` : ni image, ni rapport de '
          'capture, ni ligne de bande ; ses paires se vérifient (QM222). Copie d’avant : `verif/porte-lot-w.avant-w7.py`.',
          '- `scripts/copies_w.py` : option `--base <commit>` (sans elle, 7464d804). Copie d’avant : `scripts/copies_w.avant-w7.py`.',
          '', '### Vérifications', '',
          '- État de départ : `python3 -I %sverif/essai-plan-w.py base 150ac2d5 --lots W7,W8` → `o-essai-plan-w7.txt`.' % W,
          '- Citations des règles : `python3 -I %sscripts/w7_citations.py %splan.json W7 W8`.' % (W, W),
          '- Textes retirés sans flèche et mots périmés qui resteraient : `python3 -I %sscripts/w7_couverture.py` → '
          '`o-w7-couverture.txt` (la porte ne lit pas ces retraits ; les restes listés sont relus : en-têtes changés par une ligne '
          '« en-tête », identifiant et dernière notification gardés dans l’espace de la société, « coupé d’office » qui dit la '
          'coupure à la fermeture).' % W,
          '- Porte de chaque lot, une fois dessiné :', '',
          '```',
          '%s W7 --base 150ac2d5 --sans-comptes --avant %s' % (VERIF, AVANT_C),
          '%s W8 --base 150ac2d5 --sans-comptes --avant %s' % (VERIF, AVANT_C),
          '```', '']
    with open(W + 'plan.md', 'w', encoding='utf-8') as f:
        f.write(texte + '\n'.join(o))
    print('écrit : %splan.md (section « %s », %d lignes)' % (W, TITRE[3:], len(o)))


main()

"""Contrôle des lots de la vague B avant le dessin : ce qui resterait sur chaque page corrigée une fois ôté chaque « doit disparaître »
(ancienne formule, « 3 comptes », « trois mois offerts », « ne prend rien », « Stock » comme fonction, « neuf fonctions »,
« moi-même ici », « Paiement par lien » à 20 €, « en attente de la clôture », prix en euros entiers hors des règles), la bulle de
« Paiement par lien » sur chaque page qui nomme le forfait, et la bande des modèles des écrans nouveaux.
Lecture seule de la maquette et des lots. Écrit residus-vague-b.json à côté et en donne le résumé.
Lancer : python3 -I residus_vague_b.py"""
import collections
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb_scan as S  # noqa: E402
from formule_regex import ANCIENNE_FORMULE  # noqa: E402

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LOTS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']
DEPOT = '/home/user/piliqiediteur'
COMMIT = 'a38cd995'
MARQUES = {
    'ancienne formule': ANCIENNE_FORMULE,
    '3 comptes compris': re.compile(r'\b[23] comptes compris\b|\b3 comptes et \d+ factures compris\b|\b1 établissement, 3 comptes\b|'
                                    r'\b1 établissement et 3 comptes compris\b'),
    '3 comptes': S.MOTIFS['trois_comptes'],
    'trois mois offerts': S.MOTIFS['trois_mois'],
    'ne prend rien': S.MOTIFS['rien'],
    '« Stock » comme fonction': S.MOTIFS['stock_fonction'],
    'neuf fonctions': S.MOTIFS['neuf'],
    'moi-même ici': S.MOTIFS['moimeme'],
    'Paiement par lien à 20 €': S.PPL20,
    'en attente de la clôture': S.MOTIFS['attente_cloture'],
}
EUROS_ENTIERS = re.compile(r'(?<![\d,.])(\d{1,3}(?: \d{3})*) ?€(?! ?\d)')
BULLES = ("Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.",
          "Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent.")


def regle(fic):
    r = subprocess.run(['git', '-C', DEPOT, 'show', '%s:.claude/rules/%s' % (COMMIT, fic)], capture_output=True, text=True)
    return r.stdout


PRIX_REGLES = set()
for fic in ('abonnements-formules.md', 'abonnements.md', 'commission-paiement-en-ligne.md', 'place-des-documents.md'):
    for m in EUROS_ENTIERS.finditer(S.n(regle(fic))):
        PRIX_REGLES.add(m.group(1).replace(' ', ''))

lots = {k: json.load(open(W + 'lots/%s.json' % k, encoding='utf-8')) for k in LOTS}
residus = []
euros = []
bulles = []
modeles = []
for k, d in lots.items():
    for e in d['pages_a_corriger']:
        s = open(S.EC + e['chemin'], encoding='utf-8').read()
        v = S.visible(s)
        apres = v
        for x in sorted((S.n(y['texte'] if isinstance(y, dict) else y) for y in e.get('doit_disparaitre', [])), key=len, reverse=True):
            apres = apres.replace(x, ' ')
        voulu = ' '.join(S.n(x['texte'] if isinstance(x, dict) else x) for x in e.get('doit_apparaitre', []) + e.get('html_doit_contenir', []))
        for nom, rx in MARQUES.items():
            for m in rx.finditer(apres):
                residus.append({'lot': k, 'id': e['id'], 'chemin': e['chemin'], 'sorte': e['sorte'], 'marque': nom,
                                'contexte': apres[max(0, m.start() - 70):m.end() + 50].strip()})
        for m in EUROS_ENTIERS.finditer(apres + ' ' + voulu):
            val = m.group(1).replace(' ', '')
            if val not in PRIX_REGLES:
                t = apres + ' ' + voulu
                euros.append({'lot': k, 'id': e['id'], 'chemin': e['chemin'], 'montant': val + ' €',
                              'contexte': t[max(0, m.start() - 70):m.end() + 30].strip()})
        nomme = re.search(r'\b[Ff]orfait\b', apres + ' ' + voulu) and re.search(r'Paiement par lien', apres + ' ' + voulu)
        if nomme and e['sorte'] != 'index':
            a_bulle = any(b in voulu or b in apres for b in BULLES)
            bulles.append({'lot': k, 'id': e['id'], 'chemin': e['chemin'], 'bulle_exigee_ou_presente': bool(a_bulle)})
    for x in d['ecrans_nouveaux']:
        m_ = x.get('modele', '')
        ok = os.path.isfile(S.EC + m_) and bool(S.BANDE.search(open(S.EC + m_, encoding='utf-8').read()))
        modeles.append({'lot': k, 'id': x['id'], 'modele': m_, 'bande': ok})
        t = ' '.join(S.n(y) for y in x.get('doit_apparaitre', [])) + ' ' + json.dumps(x.get('etats', {}), ensure_ascii=False)
        nomme = re.search(r'\b[Ff]orfait\b', t) and re.search(r'Paiement par lien', t)
        if nomme:
            bulles.append({'lot': k, 'id': x['id'], 'chemin': x['chemin'],
                           'bulle_exigee_ou_presente': any(b in t for b in BULLES)})

json.dump({'prix_des_regles_en_euros_entiers': sorted(PRIX_REGLES, key=int), 'residus': residus, 'euros_entiers_hors_regles': euros,
           'bulles': bulles, 'modeles': modeles}, open(os.path.join(S.ICI, 'residus-vague-b.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print('prix des règles en euros entiers :', ', '.join(sorted(PRIX_REGLES, key=int)))
print('résidus :', len(residus), collections.Counter(r['marque'] for r in residus).most_common())
for r in residus[:60]:
    print('  %s %s [%s] %s : « %s »' % (r['id'], r['chemin'], r['sorte'], r['marque'], r['contexte'][:170]))
print('euros entiers hors des règles :', len(euros))
for r in euros[:60]:
    print('  %s %s %s : « %s »' % (r['id'], r['chemin'], r['montant'], r['contexte'][:150]))
sans = [b for b in bulles if not b['bulle_exigee_ou_presente']]
print('pages qui nomment le forfait et « Paiement par lien » :', len(bulles), '; sans bulle exigée ni présente :', len(sans))
for b in sans:
    print('  %s %s' % (b['id'], b['chemin']))
print('modèles sans bande :', [m['id'] for m in modeles if not m['bande']])

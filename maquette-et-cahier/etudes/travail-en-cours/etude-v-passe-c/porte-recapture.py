"""Porte de la recapture finale du plan V : la recapture n'est faite que si tout passe.

Copie de etude-v/verif/porte-recapture.py, étendue à la passe C (contraste AA des couleurs hors de la palette) : elle remplace
l'original (etude-v/verif/porte-recapture.py) une fois la passe C faite.

Usage :
  python3 -I porte-recapture.py               vérifie les images et les rapports de capture de toutes les pages des passes P et C
  python3 -I porte-recapture.py --commandes   écrit seulement les commandes de capture (une par dossier et par 60 pages, lot
                                              ECH-VR-<dossier>) des pages à recapturer qui n'ont pas encore leurs images à jour et des
                                              pages dont une image manque, puis, sur la sortie d'erreur, le compte et la taille estimée
  python3 -I porte-recapture.py --bilan       écrit seulement le compte : pages à recapturer, images à recapturer, images manquantes,
                                              taille estimée
  option --avec-lots-v                        (si la passe C a été lancée avec --avec-lots-v, QM109) : les pages des lots V que la
                                              liste de la passe C exclut sont comptées aussi parmi les pages de la passe C
  option --echantillon <n>                    taille de l'échantillon (30 par défaut, jamais moins)
  option --nouvel-echantillon                 refait l'échantillon même si o-porte-recapture-echantillon.json vaut encore

Pages :
 - celles de la passe P (etude-v/scripts/passe-p-liste.json : pages changées à leur place, pages à part créées, copies) ;
 - celles de la passe C (etude-v/passe-c/passe-c-liste.json : pages changées à leur place, pages à part créées, copies refaites) ;
   les galeries changées par la passe C (liens en sombre) ne sont pas des écrans et n'ont pas d'images : elles ne se capturent
   pas ; les écrans de la maquette unique gardés sans page à part (« sans_page_a_part ») ne changent pas et ne se recapturent pas ;
 - hors des pages d'abonnement (décision de l'éditeur du 19/12/2026 : aucun travail sur les abonnements, il va les changer ;
   palette_c.abonnement(), passe-c/mesure/abonnements-exclus.txt) : ni recapturées ni vérifiées ici, elles se captureront à leur
   redessin.
Pages sans changement visible (QM111 a, décision de Claude, option recommandée, 19/12/2026) : celles de
passe-c/mesure/sans-changement-rendu.txt (aucune couleur rendue ne change à l'état capturé, hors des pages dont la fenêtre ouverte
descend sous la bande) sont « image inchangée, pas de recapture », si l'échantillon le confirme : au moins 30 d'entre elles, tirées
au hasard, sont capturées à neuf hors de la maquette (outils/comparer_capture.py : dessin-26b/outils/cap.js, la capture des lots)
et comparées au pixel à leurs images de la maquette (WebP sans perte). Une page de l'échantillon qui diffère passe dans les pages à
recapturer ; et si une seule diffère, la liste « image inchangée » ne tient pas (une image ne change pas sans que l'échantillon le
voie) : toutes ses pages se recapturent (avertissement). Le résultat de l'échantillon s'écrit dans
o-porte-recapture-echantillon.json et sert tant que le commit de la maquette, la liste et les pages tirées n'ont pas changé.
Chaque page se capture une fois après les passes : dans son lot V (rapport dessin-1d/ECH-V<n>/rapport-cumule.json), ou à la
recapture finale, dossier par dossier, par dessin-1d/outils/cap-lot.sh ECH-VR-<dossier> <EC>/<dossier> <noms…> (rapport
dessin-1d/ECH-VR-<dossier>/rapport-cumule.json). Une page d'un lot V dont les images sont plus vieilles que la page (page changée
après la capture de son lot, par la passe C avec --avec-lots-v) se recapture à la recapture finale avec son dossier : sa commande
est écrite par --commandes, et son entrée se lit alors dans le rapport ECH-VR-<son dossier>.
Vérifications :
  1. chaque page a ses images : quatre (clair et sombre, 1 280 et 390 px), ou celles de sa ligne de dessin-26b/variantes.json (deux
     pour les pages d'impression N26.6, QM104 a) ; chaque image est non vide, et, hors des pages « image inchangée », plus récente
     que la page ;
  2. chaque page à recapturer a son entrée dans le rapport de capture de son lot V, ou de ECH-VR-<son dossier> (le rapport est rangé
     par nom de page : chaque page se lit dans le rapport de son lot ou de son dossier, jamais dans celui d'un autre dossier ; une
     page d'un lot V recapturée à la recapture finale se lit dans ECH-VR-<son dossier>) ;
  3. aucune ligne de ces entrées ne contient « contraste » ;
  4. l'échantillon des pages « image inchangée » est identique au pixel à leurs images.
Sortie : l'écran et etude-v/passe-c/o-porte-recapture.txt ; 0 si tout passe, 1 sinon.
"""
import collections
import hashlib
import json
import os
import random
import subprocess
import sys

R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
D1 = R + 'dessin-1d/'
ICI = R + 'etude-v/passe-c/'
sys.path.insert(0, ICI)
sys.path.insert(0, ICI + 'outils')
import palette_c as C  # noqa: E402
import comparer_capture  # noqa: E402

L = json.load(open(R + 'etude-v/scripts/passe-p-liste.json', encoding='utf-8'))
LC = json.load(open(ICI + 'passe-c-liste.json', encoding='utf-8'))
PLAN = json.load(open(R + 'etude-v/plan.json', encoding='utf-8'))
VARIANTES = json.load(open(R + 'dessin-26b/variantes.json', encoding='utf-8'))
QUATRE = ['clair-1280', 'sombre-1280', 'clair-390', 'sombre-390']
IMPRESSION = {'images-module-26/N26.6-impression-liste-des-factures.html', 'images-module-26/N26.6-impression-fiche-d-une-facture.html'}
SANS_RENDU_FICHIER = ICI + 'mesure/sans-changement-rendu.txt'
ECHANTILLON_FICHIER = ICI + 'o-porte-recapture-echantillon.json'
LOT_DE = {x['page']: k for k, xs in PLAN['lots'].items() for x in xs}
PAGES_P = set(L['en_place']) | {x['page'] for x in L['a_part']} | {x['copie'] for x in L['copies']}
PAGES_C = set(LC['en_place']) | {x['page'] for x in LC['a_part']} | {x['copie'] for x in LC['copies']}
if '--avec-lots-v' in sys.argv:
    PAGES_C |= {x['page'] for x in LC['exclues'] if not x['page'].endswith('/index.html')}
ABONNEMENTS = sorted(p for p in PAGES_P | PAGES_C if C.abonnement(p))
PAGES_P -= set(ABONNEMENTS)
PAGES_C -= set(ABONNEMENTS)
PAGES = sorted(PAGES_P | PAGES_C)


def arg(nom, defaut=None):
    for i, a in enumerate(sys.argv):
        if a == nom and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return defaut


def variantes(pg):
    if pg in IMPRESSION:
        return ['clair-1280', 'sombre-1280']
    return VARIANTES.get(pg.split('/')[-1][:-5], QUATRE)


def image(pg, v):
    return EC + pg[:-5] + '-' + v + '.webp'


def manquantes(pg):
    """Images absentes, vides ou tronquées de la page."""
    return [v for v in variantes(pg) if not os.path.exists(image(pg, v)) or os.path.getsize(image(pg, v)) < 5000]


def a_jour(pg, inchangee=False):
    """Liste des problèmes d'images d'une page (vide si ses images sont à jour) ; une page « image inchangée » garde ses images
    d'avant la passe : seules l'absence et la troncature comptent."""
    out = []
    for v in variantes(pg):
        w = image(pg, v)
        if not os.path.exists(w):
            out.append('image absente ' + w)
        elif os.path.getsize(w) < 5000:
            out.append('image vide ou tronquée ' + w)
        elif not inchangee and os.path.getmtime(w) < os.path.getmtime(EC + pg):
            out.append('image plus vieille que la page ' + w)
    return out


def a_la_recapture(pg):
    """Vrai si la page se capture à la recapture finale (ECH-VR-<dossier>) : page hors des lots V, ou page d'un lot V dont les
    images sont plus vieilles que la page (changée après la capture de son lot)."""
    if pg not in LOT_DE:
        return True
    return any(p.startswith('image plus vieille que la page ') for p in a_jour(pg))


# ---------------------------------------------------------------- pages sans changement visible et leur échantillon
def sans_rendu():
    """Pages de mesure/sans-changement-rendu.txt (section 2), hors des pages dont la fenêtre descend sous la bande."""
    out, dans = [], False
    for ligne in open(SANS_RENDU_FICHIER, encoding='utf-8'):
        if ligne.startswith('## 2.'):
            dans = True
            continue
        if ligne.startswith('## '):
            dans = False
        if dans and ligne.startswith('- ') and '(fenêtre sous la bande)' not in ligne:
            out.append(ligne[2:].strip())
    return sorted(set(out) & set(PAGES))


def empreinte(pages):
    h = hashlib.sha256()
    for p in pages:
        h.update(p.encode())
        h.update(open(EC + p, 'rb').read() if os.path.exists(EC + p) else b'-')
    return h.hexdigest()[:16]


def echantillon(candidats):
    """Résultat de l'échantillon (lu dans ECHANTILLON_FICHIER s'il vaut encore, sinon refait)."""
    n = max(30, int(arg('--echantillon', '30')))
    tete = subprocess.run(['git', '-C', R + 'maquette', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    liste_h = hashlib.sha256(open(SANS_RENDU_FICHIER, 'rb').read()).hexdigest()[:16]
    if os.path.exists(ECHANTILLON_FICHIER) and '--nouvel-echantillon' not in sys.argv:
        e = json.load(open(ECHANTILLON_FICHIER, encoding='utf-8'))
        if (e['commit'], e['liste'], len(e['pages'])) == (tete, liste_h, min(n, len(candidats))) and \
                set(e['pages']) <= set(candidats) and e['empreinte'] == empreinte(e['pages']):
            return e
    graine = int.from_bytes(os.urandom(4), 'big')
    tirees = sorted(random.Random(graine).sample(candidats, min(n, len(candidats))))
    res = comparer_capture.comparer(tirees, 'maquette')
    e = {'commit': tete, 'liste': liste_h, 'graine': graine, 'pages': tirees, 'empreinte': empreinte(tirees),
         'resultats': {p: res.get(p, {'erreur': 'non capturée'}) for p in tirees}}
    with open(ECHANTILLON_FICHIER, 'w', encoding='utf-8') as f:
        json.dump(e, f, ensure_ascii=False, indent=1)
    return e


CANDIDATS = sans_rendu()
pb, av = [], []
ECH = echantillon(CANDIDATS) if CANDIDATS else None
DIFFERENTES = sorted(p for p, r in (ECH['resultats'] if ECH else {}).items() if any(x is not None for x in r.values()))
if ECH and DIFFERENTES:
    INCHANGEES = set()
    av.append('échantillon des pages sans changement visible : %d sur %d diffèrent de leurs images (%s…) : la liste « image '
              'inchangée » ne tient pas, ses %d pages se recapturent' % (len(DIFFERENTES), len(ECH['pages']),
                                                                         ', '.join(DIFFERENTES[:3]), len(CANDIDATS)))
else:
    INCHANGEES = set(CANDIDATS)
A_RECAPTURER = sorted(p for p in PAGES if p not in INCHANGEES)


def taille_estimee(pages_variantes):
    """Octets estimés des images à capturer : taille de l'image d'aujourd'hui, sinon moyenne des images de cette variante."""
    moy = collections.defaultdict(list)
    for pg in PAGES:
        for v in variantes(pg):
            w = image(pg, v)
            if os.path.exists(w):
                moy[v].append(os.path.getsize(w))
    m = {v: sum(x) / len(x) for v, x in moy.items() if x}
    tot = 0
    for pg, v in pages_variantes:
        w = image(pg, v)
        tot += os.path.getsize(w) if os.path.exists(w) and os.path.getsize(w) >= 5000 else m.get(v, 0)
    return tot


def bilan():
    pages = [pg for pg in A_RECAPTURER if os.path.exists(EC + pg) and a_jour(pg) and a_la_recapture(pg)]
    pages += [pg for pg in sorted(INCHANGEES) if os.path.exists(EC + pg) and manquantes(pg)]
    images = [(pg, v) for pg in pages for v in variantes(pg)]
    manque = [(pg, v) for pg in pages for v in manquantes(pg)]
    return pages, images, manque


if '--commandes' in sys.argv or '--bilan' in sys.argv:
    pages, images, manque = bilan()
    if '--commandes' in sys.argv:
        par = collections.defaultdict(list)
        for pg in pages:
            d, b = pg[:-5].split('/', 1)
            par[d].append(b)
        for d, noms in sorted(par.items()):
            for i in range(0, len(noms), 60):
                print('bash %sdessin-1d/outils/cap-lot.sh ECH-VR-%s %s%s %s' % (R, d, EC, d, ' '.join(noms[i:i + 60])))
    print('à recapturer : %d pages, %d images (dont %d manquantes) ; taille estimée %.0f Mo ; pages sans changement visible '
          '« image inchangée » : %d (échantillon %s) ; pages d’abonnement hors de la recapture : %d%s' % (
              len(pages), len(images), len(manque), taille_estimee(images) / 1e6, len(INCHANGEES),
              ('%d pages, %d diffèrent' % (len(ECH['pages']), len(DIFFERENTES))) if ECH else 'aucun', len(ABONNEMENTS),
              ''.join('\n  avertissement : ' + a for a in av)),
          file=sys.stderr if '--commandes' in sys.argv else sys.stdout)
    sys.exit(0)

rapports = {}


def rapport(lot):
    if lot not in rapports:
        f = D1 + lot + '/rapport-cumule.json'
        rapports[lot] = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else None
    return rapports[lot]


for p in DIFFERENTES:
    r = ECH['resultats'][p]
    av.append('échantillon : %s diffère de ses images (%s)' % (p, ' ; '.join('%s %s' % kv for kv in sorted(r.items()) if kv[1])))

for pg in PAGES:
    if not os.path.exists(EC + pg):
        pb.append('page absente ' + pg)
        continue
    if pg in INCHANGEES:
        pb += a_jour(pg, inchangee=True)
        continue
    pb += a_jour(pg)
    d, b = pg[:-5].split('/', 1)
    lots = []
    if pg in LOT_DE:
        rvr = rapport('ECH-VR-' + d)
        if rvr is not None and b in rvr:
            lots.append('ECH-VR-' + d)
        lots.append('ECH-' + LOT_DE[pg])
    else:
        lots.append('ECH-VR-' + d)
    lot = lots[0]
    r = rapport(lot)
    if r is None:
        pb.append('rapport de capture absent : dessin-1d/%s/rapport-cumule.json (page %s)' % (lot, pg))
        continue
    if b not in r:
        pb.append('page sans entrée dans le rapport de capture de %s : %s' % (lot, pg))
        continue
    for ligne in r[b]:
        if 'contraste' in ligne:
            pb.append('%s : %s (%s)' % (pg, ligne[:200], lot))

sortie = ['recapture finale du plan V : %d pages des passes P et C (%d de la passe P, %d de la passe C, %d des deux) ; %d « image '
          'inchangée » (échantillon : %s) ; %d pages d’abonnement hors de la recapture ; %d problèmes ; %d avertissements' % (
              len(PAGES), len(PAGES_P), len(PAGES_C), len(PAGES_P & PAGES_C), len(INCHANGEES),
              ('%d pages, %d diffèrent' % (len(ECH['pages']), len(DIFFERENTES))) if ECH else 'aucun', len(ABONNEMENTS), len(pb),
              len(av))]
sortie += ['  PROBLÈME ' + l for l in pb] + ['  à relire ' + l for l in av]
print('\n'.join(sortie[:400]))
if len(sortie) > 400:
    print('  … (%d lignes de plus dans o-porte-recapture.txt)' % (len(sortie) - 400))
with open(ICI + 'o-porte-recapture.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(sortie) + '\n')
sys.exit(1 if pb else 0)

"""Outils communs aux contrôles venus de l'étude V (c-totaux, c-ordre-annonce, c-par-page, c-cellule-etat, c-filtre-couleur,
c-stripe, c-dates-calculees, c-bande-ecran, c-api, c-contraste). Ils s'ajoutent à commun.py, qu'ils ne changent pas.

- lecture brute d'une page, du dossier de travail ou du commit demandé (« --commit <sha> », lu par `git cat-file --batch`,
  comme commun.lire_fichiers, sans rien extraire) ;
- tableau des états (registre.json : mots et couleurs de etude-u/etats-et-couleurs.md, QM94) ;
- couleurs des modificateurs de la maquette (« --ok », « --attention », « --danger », « --info », « --neutre ») ;
- pages à lire : pages suivies (pages-suivies.json), copies identiques et galeries pour les textes ;
- jour de l'écran d'une page (registre : « jour_des_images » et « jours_illustratifs »).

Copie de etude-v/controles/outils_v.py ; seule la lecture brute (« brut ») change : elle suit « --commit ».
Lancer chaque contrôle avec python3 -I, depuis n'importe quel dossier.
"""
import datetime
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c

MOD_COULEUR = {'ok': 'vert', 'success': 'vert', 'succes': 'vert', 'fait': 'vert',
               'attention': 'orange', 'att': 'orange', 'warning': 'orange', 'attente': 'orange',
               'danger': 'rouge', 'dan': 'rouge', 'ko': 'rouge', 'err': 'rouge',
               'info': 'bleu', 'primary': 'bleu',
               'neutre': 'neutre', 'gris': 'neutre', 'gray': 'neutre', 'off': 'neutre', 'muted': 'neutre',
               'accent': 'accent'}


def neutre(coul):
    return 'neutre' if coul in ('gris', 'défaut', None, '') else coul


def etats(reg):
    """{mot: couleur} du tableau des états, sans les entrées tronquées (« Rendu le 02/ », « En attente de 15: »)."""
    mots = ((reg.get('etats') or {}).get('mots')) or {}
    return {k: v['couleur'] for k, v in mots.items() if not re.search(r'[/:]$|\(essai|\d', k)}


def source_etats(reg):
    return (reg.get('etats') or {}).get('source', 'etude-u/etats-et-couleurs.md (QM94)')


def singulier(mot):
    """« Ouverts » → « Ouvert », « Non lus » → « Non lu », « Fermées » → « Fermée » (dernier mot seulement)."""
    m = c.ns(mot).strip()
    m = re.sub(r'\s+\d[\d ]*$', '', m)
    parties = m.split(' ')
    d = parties[-1]
    if len(d) > 3 and d.endswith('s') and not d.endswith('ss'):
        d = d[:-1]
    parties[-1] = d
    return ' '.join(parties)


def jour_de_la_page(page, reg):
    """Jour de l'écran (datetime.date) : jour illustratif propre à la page, sinon jour des images (03/12/2027)."""
    for j in reg.get('jours_illustratifs') or []:
        if re.search(j['page'], page):
            return date(j['jour'])
    return date(reg.get('jour_des_images') or '03/12/2027')


def date(s):
    m = re.fullmatch(r'(\d{1,2})/(\d{2})/(\d{4})', c.ns(s).strip())
    if not m:
        return None
    try:
        return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    except ValueError:
        return None


def jj(d):
    return d.strftime('%d/%m/%Y')


# ---------------------------------------------------------------- lecture brute, dossier de travail ou commit
_LOT = {'proc': None, 'cache_cle': None, 'cache_txt': None}


def _lecteur():
    if _LOT['proc'] is None:
        _LOT['proc'] = subprocess.Popen(['git', '-C', c.DEPOT, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    return _LOT['proc']


def brut(page):
    """Texte brut d'une page (chemin depuis EC) : du commit demandé par « --commit », sinon du dossier de travail.
    Une page absente du commit lève OSError, comme un fichier absent du dossier de travail."""
    commit = c.commit_demande()
    cle = (commit, page)
    if _LOT['cache_cle'] == cle:
        return _LOT['cache_txt']
    if commit:
        pr = _lecteur()
        pr.stdin.write(('%s:%s%s\n' % (commit, c.PREF, page)).encode())
        pr.stdin.flush()
        hdr = pr.stdout.readline().decode()
        if hdr.endswith('missing\n'):
            raise OSError('page absente du commit %s : %s' % (commit, page))
        n = int(hdr.split()[2])
        data = pr.stdout.read(n)
        pr.stdout.read(1)
        txt = data.decode('utf-8', errors='replace')
    else:
        with open(os.path.join(c.EC, page), encoding='utf-8', errors='replace') as f:
            txt = f.read()
    _LOT['cache_cle'], _LOT['cache_txt'] = cle, txt
    return txt


ASIDE = re.compile(r'<aside\b[^>]*\bclass="annotation[^"]*"[^>]*>.*?</aside>', re.S)


def sans_bande(t):
    return ASIDE.sub(' ', t)


def pages_textes():
    """Pages dont les textes peuvent changer : pages suivies, copies identiques (titre et description propres) et galeries
    (index.html) ; jamais une page d'origine d'une page à part (la maquette unique ne change pas, ecrans.md l. 17), ni une
    version remplacée."""
    ps = c.pages_suivies()
    out = [x['page'] for x in ps['suivies']]
    for x in ps['ecartees']:
        if x['raison'] == 'copie identique' or (x['raison'] == 'pas un écran' and x['page'].endswith('/index.html')):
            out.append(x['page'])
    return sorted(set(out))

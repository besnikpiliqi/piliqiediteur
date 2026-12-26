"""Prépare la publication d'une ou plusieurs parties construites en une page claude.ai (Artifact).

Usage :  python3 -I publier.py <dossier de publication> <titre> <NN> [<NN> …]
Écrit :  <dossier>/page.html          la page d'entrée (contenu seul, sans squelette : l'outil de publication l'ajoute)
         <dossier>/sommaire.html      la même entrée, document complet, cible des liens « ← Index »
         <dossier>/NN/…               les pages de chaque partie et leur styles/ (copiées de parties/NN/sortie/)
         <dossier>/fichiers.json      carte « chemin publié -> fichier » pour le paramètre `files`
Une seule partie : ses pages sont à la racine (pas de sous-dossier NN/).
"""
import html as htmllib
import json
import os
import re
import shutil
import sys

ICI = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{--bg:#f7f8fa;--fg:#14202b;--mut:#5b6876;--card:#fff;--ln:#dde3ea;--ac:#0f6e56;--acbg:#e6f4ef;--warn:#b45309;--ex:#2563eb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a;--ex:#7aa7ff}}
:root[data-theme="dark"]{--bg:#0f151b;--fg:#e8edf2;--mut:#a3afbb;--card:#18212a;--ln:#2a3641;--ac:#5fd0ad;--acbg:#12342b;--warn:#f2a54a;--ex:#7aa7ff}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.w{max-width:1000px;margin:0 auto;padding:24px max(5vw,16px,env(safe-area-inset-right,0px)) 64px max(5vw,16px,env(safe-area-inset-left,0px))}
h1{font-size:32px;line-height:1.1;letter-spacing:-.02em;margin:0 0 6px}
h2{font-size:20px;margin:28px 0 6px}
h3{font-size:16px;margin:0}
p{margin:6px 0}.m{color:var(--mut)}
.go{display:inline-block;margin:10px 10px 6px 0;padding:12px 22px;background:var(--ac);color:var(--bg);font-weight:700;border-radius:10px;text-decoration:none}
.card{background:var(--card);border:1px solid var(--ln);border-radius:12px;padding:14px 16px;margin:10px 0}
.card .c{font-weight:700;color:var(--ac)}
ul.s{list-style:none;margin:8px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.s a{display:inline-block;padding:4px 10px;border:1px solid var(--ln);border-radius:999px;background:var(--acbg);color:var(--fg);text-decoration:none;font-size:14px}
ul.s a:hover{border-color:var(--ac)}
a{color:var(--ac)}
.leg{border-left:4px solid var(--ac);padding:4px 12px;margin:16px 0}
.leg b.o{color:var(--warn)}.leg b.x{color:var(--ex)}
.parties{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.parties .card{margin:0;min-width:0}
"""


def lire(p):
    with open(p, encoding='utf8') as f:
        return f.read()


def ecrire(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf8') as f:
        f.write(s)


def corps_index(nn):
    """Le corps de sortie/index.html de la partie (titre, Commencer, légende, cartes)."""
    s = lire(os.path.join(ICI, 'parties', nn, 'sortie', 'index.html'))
    m = re.search(r'<div class="w">(.*)</div></body>', s, re.S)
    if not m:
        raise SystemExit('Partie %s : index.html illisible' % nn)
    return m.group(1)


def main():
    if len(sys.argv) < 4:
        raise SystemExit('usage : python3 -I publier.py <dossier> <titre> <NN> [<NN> …]')
    dest, titre, parties = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    os.makedirs(dest)
    seule = len(parties) == 1
    fichiers = {}
    for nn in parties:
        src = os.path.join(ICI, 'parties', nn, 'sortie')
        if not os.path.isfile(os.path.join(src, 'index.html')):
            raise SystemExit('Partie %s : lancer construire.py' % nn)
        pre = '' if seule else nn + '/'
        retour = 'sommaire.html' if seule else '../sommaire.html#p-%s' % nn
        for racine, _, noms in os.walk(src):
            for f in noms:
                p = os.path.join(racine, f)
                rel = os.path.relpath(p, src).replace(os.sep, '/')
                if rel == 'index.html':
                    continue
                q = os.path.join(dest, pre + rel)
                if f.endswith('.html'):
                    s = lire(p).replace('<a class="essai-retour" href="index.html">', '<a class="essai-retour" href="%s">' % retour)
                    ecrire(q, s)
                else:
                    os.makedirs(os.path.dirname(q), exist_ok=True)
                    shutil.copy2(p, q)
                fichiers[pre + rel] = q
    esc = htmllib.escape
    if seule:
        corps = corps_index(parties[0])
    else:
        o = ['<h1>%s</h1>' % esc(titre),
             '<p class="m">Chaque partie s’ouvre sur son sommaire ; « Commencer » suit son parcours principal.</p><div class="parties">']
        for nn in parties:
            c = corps_index(nn)
            m = re.search(r'<a class="go" href="([^"]+)">Commencer</a>', c)
            h = re.search(r'<h1>(.*?)</h1>', c)
            o.append('<div class="card" id="p-%s"><h3><span class="c">Partie %s</span></h3><p class="m">%s</p>'
                     '<a class="go" href="%s/%s">Commencer</a></div>' % (esc(nn), esc(nn), h.group(1) if h else '', esc(nn), m.group(1) if m else 'index.html'))
        o.append('</div>')
        corps = '\n'.join(o)
    page = ('<title>%s</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<style>%s</style>\n<div class="w">%s</div>\n'
            % (esc(titre), CSS, corps))
    ecrire(os.path.join(dest, 'page.html'), page)
    som = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>%s</title><style>%s</style></head><body><div class="w">%s</div></body></html>' % (esc(titre), CSS, corps))
    ecrire(os.path.join(dest, 'sommaire.html'), som)
    fichiers['sommaire.html'] = os.path.join(dest, 'sommaire.html')
    with open(os.path.join(dest, 'fichiers.json'), 'w', encoding='utf8') as f:
        json.dump(fichiers, f, ensure_ascii=False, indent=0)
    taille = sum(os.path.getsize(v) for v in fichiers.values())
    print('%s : %d fichiers, %.1f Mo' % (dest, len(fichiers) + 1, taille / 1e6))


if __name__ == '__main__':
    main()

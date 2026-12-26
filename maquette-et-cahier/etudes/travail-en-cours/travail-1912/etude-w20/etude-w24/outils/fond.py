# Pour une page à fenêtre : ce qui reste du contenu de la vue derrière le voile (titres h2/h3, lignes de tableau, boutons)
import re,sys,html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def txt(x): return html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
for p in sys.argv[1:]:
    s=open(EC+p,encoding='utf-8').read()
    a=re.search(r'<aside class="annotation".*?</aside>',s,re.S)
    if a: s=s[:a.start()]+s[a.end():]
    mm=re.search(r'<main[^>]*>(.*)</main>',s,re.S)
    main=mm.group(1) if mm else s
    # retirer la fenêtre : premier élément class contenant voile/modale/dialog
    v=re.search(r'<(div|section|dialog)[^>]*class="[^"]*\b(voile|modale|overlay|fen-voile|dlg)\b',main)
    fond=main[:v.start()] if v else main
    apres=main[v.start():] if v else ''
    print('=====',p,'| voile:',bool(v),'| fond',len(fond),'car | tr',fond.count('<tr'),'| après-voile tr',apres.count('<tr'))
    print('   h2/h3 du fond:',[txt(x)[:50] for x in re.findall(r'<h[23][^>]*>(.*?)</h[23]>',fond,re.S)][:12])
    print('   fin du fond:',txt(fond)[-300:])

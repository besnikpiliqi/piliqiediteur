"""Construit les pages du site depuis src/pages. python3 -I construire.py [SP8 ...]
Une page de src/pages : première ligne « titre | description », puis <style>…</style> facultatif, puis le contenu de <main>.
La tête, le pied, les icônes et les styles viennent de l'accueil (site/SP1-accueil.html) ; src/commun.css les complète."""
import os,re,sys
D=os.path.dirname(os.path.abspath(sys.argv[0]))+'/'
L=lambda f:open(D+f,encoding='utf-8').read()
A=L('site/SP1-accueil.html'); css=A[A.index('<style>')+7:A.index('</style>')]; tete=A[A.index('<body>')+6:A.index('<main')]; pied=A[A.index('<footer'):A.index('</footer>')+9]; commun=L('src/commun.css')
UT=lambda n:f'<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{n}"/></svg>'
INS='../images-module-2/A2-inscription-siren.html'
METIER=dict(re.findall(r'href="SP5-pour-votre-activite.html#([a-z-]+)">(<svg.*?</svg>)',A))
def raccourcis(s):
    """[[i:nom]] icône ; [[img:nom|largeur|hauteur|texte]] capture claire et sombre ; [[gestes]] bouton du haut ; [[appel:titre|texte]] appel final ; [[fn:Nom]] étiquette d'une fonction"""
    s=re.sub(r'\[\[i:([a-z-]+)\]\]',lambda m:UT(m[1]),s)
    s=re.sub(r'\[\[img:([^|\]]+)\|(\d+)\|(\d+)\|([^\]]*)\]\]',lambda m:f'<picture><source srcset="images/{m[1]}-sombre.webp" media="(prefers-color-scheme:dark)"><img src="images/{m[1]}-clair.webp" width="{m[2]}" height="{m[3]}" alt="{m[4]}" loading="lazy"></picture>',s)
    s=re.sub(r'\[\[metier:([a-z-]+)\]\]',lambda m:METIER[m[1]].replace(' slice"',' meet"'),s)
    s=s.replace('[[gestes]]',f'<div class="gestes"><a class="bouton b-blanc" href="{INS}">Inscrire ma société{UT("droite")}</a></div>')
    s=re.sub(r'\[\[fn:([^\]]+)\]\]',lambda m:f'<a class="fonction" href="SP8-abonnements.html#fonctions">Avec « {m[1]} »</a>',s)
    s=re.sub(r'\[\[appel:([^|\]]+)\|([^\]]*)\]\]',lambda m:f'<section class="bande appel"><div class="cadre"><div><h2>{m[1]}</h2><p>{m[2]}</p></div><div class="gestes"><a class="bouton b-blanc" href="{INS}">Inscrire ma société</a></div></div></section>',s)
    s=re.sub(r'(?<=>)[^<]+',lambda m:re.sub(r' (?=[;:?!%»€](?:\W|$))','\u00a0',re.sub(r'« ','«\u00a0',re.sub(r'(\d) (?=(?:Go|Ko|Mo|h|nuits?|jours|mois|ans)\b)','\\1\u00a0',m[0]))),s)
    s=re.sub(r'(?<=>)[^<]+',lambda m:re.sub(r'(\d) (?=\d{3}\b)','\\1\u00a0',m[0]),s)
    if '[[' in s: sys.exit('raccourci inconnu : '+s[s.index('[['):][:80])
    return s
icones=L('src/icones.svg') if os.path.exists(D+'src/icones.svg') else ''
tete=tete.replace('</defs></svg>',icones+'</defs></svg>',1)
for f in sorted(os.listdir(D+'src/pages')):
    if not f.endswith('.html') or (sys.argv[1:] and not any(f.startswith(x+'-') for x in sys.argv[1:])): continue
    s=L('src/pages/'+f); l,s=s.split('\n',1); titre,desc=[x.strip() for x in l.split('|')]; m=re.match(r'\s*<style>(.*?)</style>\s*',s,re.S); propre=m[1] if m else ''; s=s[m.end():] if m else s
    t=tete.replace(f'<a href="{f}"',f'<a href="{f}" aria-current="page"')
    h=f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{titre}</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{desc}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="polices/red-hat-display-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{css}
{commun}
{propre.strip()}
</style>
</head>
<body>{t}<main id="contenu">
{raccourcis(s.strip())}
</main>

{pied}
</body>
</html>
'''
    open(D+'site/'+f,'w',encoding='utf-8').write(h); print(f,len(h)//1024,'Ko')

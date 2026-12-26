"""Texte et liens d'une page du site. python3 -I texte.py PAGE"""
import re,sys,html
s=open(sys.argv[1],encoding='utf-8').read(); b=s[s.index('<main'):s.index('</main>')]
b=re.sub(r'<(style|svg|script).*?</\1>','',b,flags=re.S)
b=re.sub(r'<h([1-4])[^>]*>',lambda m:'\n'+'#'*int(m[1])+' ',b); b=re.sub(r'<(section|article|div|details)[^>]*\bid="([^"]+)"[^>]*>',r'\n{#\2} ',b)
b=re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>',lambda m:f'[{re.sub("<[^>]+>"," ",m[2]).strip()}]({m[1]}) ',b,flags=re.S); b=re.sub(r'<img\b[^>]*src="([^"]*)"[^>]*alt="([^"]*)"[^>]*>',r'\n![\2](\1)',b)
b=re.sub(r'<li[^>]*>','\n- ',b); b=re.sub(r'<(td|th)[^>]*>',' | ',b); b=re.sub(r'</(p|li|h\d|div|section|dt|dd|tr|summary|figcaption)>','\n',b)
b=html.unescape(re.sub(r'<[^>]+>',' ',b)); print(re.sub(r'\n[ \t\n]*\n','\n',re.sub(r'[ \t]+',' ',b)).strip())

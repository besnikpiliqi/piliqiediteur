import re,html,sys,os
b='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
n=sys.argv[1]
f=b+'images-module-1d/images-module-14-'+n+'.html'
if not os.path.exists(f): f=b+'images-module-14/'+n+'.html'
s=open(f).read()
s=re.sub(r'<(style|script|svg).*?</\1>','',s,flags=re.S)
s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
s=re.sub(r'<button[^>]*data-a="(chcase|chadd)"[^>]*>.*?</button>','',s,flags=re.S)
s=re.sub(r'<(/?(div|section|tr|li|h\d|p|button|a|summary|nav|header|form|table|dialog|aside)\b)[^>]*>',lambda m:'\n'+('['+re.search(r'data-a="([^"]*)"',m.group(0)).group(1)+']' if 'data-a=' in m.group(0) else ''),s)
t=re.sub(r'<[^>]+>','',s); t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
i=t.find('[navclose]'); i=i if i>0 else t.find('Règles fiscales')
print(t[i:i+(int(sys.argv[2]) if len(sys.argv)>2 else 3500)])

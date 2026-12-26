"""Pages publiques annexes au bleu du site : contrat de sous-traitance, sous-traitants, formulaire de récupération. python3 -I src/annexes.py"""
import re,shutil,os
E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'; V='/dev/shm/retires/vertes/'
G=open(E+'images-module-2b/N12-cookies-et-traceurs.html',encoding='utf-8').read()
G=re.sub(r'href="((?:N|C|A)\d)',r'href="../images-module-2b/\1',G)
a,z=G.index('<section class="haut page">'),G.index('</main>')
LEG='<h2>Pages légales</h2><nav><a href="../images-module-2b/N9-mentions-legales.html">Mentions légales</a><a href="../images-module-2b/N10-politique-de-confidentialite.html">Politique de confidentialité</a><a href="../images-module-2b/N11-conditions-generales.html">Conditions générales</a></nav>'
def page(f,titre,desc,intro,version,corps,somm,avant):
    t=G[:a]+f'<section class="haut page"><div class="cadre"><h1 style="max-width:22ch">{titre}</h1><p style="max-width:70ch">{intro}</p>'+(f'<span class="version"><i></i>{version}</span>' if version else '')+f'</div></section>\n<section class="bande"><div class="cadre article legal"><div class="corps">{corps}</div><aside>'+(f'<h2>Dans cette page</h2><nav style="margin-bottom:22px">{somm}</nav>' if somm else '')+LEG+'</aside></div></section>\n'+G[z:]
    t=re.sub(r'<title>.*?</title>',f'<title>{titre}</title>',t); t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+desc,t)
    ann=re.search(r'<aside class="annotation[\s\S]*?</aside>',avant)
    if ann: t=t.replace('</body>',ann[0]+'</body>')
    if not os.path.exists(V+os.path.basename(f)): shutil.copy(E+f,V)
    open(E+f,'w',encoding='utf-8').write(t); print(f,len(t))
def lire(f): return open(V+os.path.basename(f) if os.path.exists(V+os.path.basename(f)) else E+f,encoding='utf-8').read()
def contenu(s,liste):
    b=s[s.find('<section class="legal__bloc"'):s.find('</article>')]; b=re.sub(r'<svg[\s\S]*?</svg>','',b)
    b=re.sub(r'<section class="legal__bloc" id="(\w+)"><h2 class="[^"]*">',r'<section id="\1"><h2>',b)
    def table(m):
        R=re.findall(r'<li>([\s\S]*?)</li>',m[0]); rows=[re.findall(r'<span class="legal__etiq">(.*?)</span>((?:(?!<span class="legal__etiq">)[\s\S])*)',x) for x in R]
        def net(v):
            v=v.replace('<span class="a-remplir">','\x01'); n=v.count('\x01'); v=v.replace('</span>','\x02',n) if n else v; v=re.sub(r'</?span[^>]*>','',v); return v.replace('\x01','<span class="vide-a-remplir">').replace('\x02','</span>')
        return '<div class="table"><table><thead><tr>'+''.join(f'<th>{k}</th>' for k,_ in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td data-t="{k}">{net(v)}</td>' for k,v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    b=re.sub(r'<ul class="legal__donnees">[\s\S]*?</ul>',table,b); b=b.replace('<span class="a-remplir">','<span class="vide-a-remplir">').replace('<a href="#">liste publiée</a>',f'<a href="{liste}">liste publiée</a>')
    s2=''.join(f'<a href="#{i}">{t}</a>' for i,t in re.findall(r'<li><a href="#(\w+)">(.*?)</a></li>',s[s.find('legal__sommaire'):s.find('<section')]))
    return b,s2
M='images-module-21/N21.10-'
s=lire(M+'contrat-de-sous-traitance-page-publique.html'); c,n=contenu(s,'N21.10-sous-traitants-de-piliqi-page-publique.html')
page(M+'contrat-de-sous-traitance-page-publique.html','Contrat de sous-traitance','Comment PILIQI traite les données de votre société, pour son compte.','Comment nous traitons, pour votre société, les données personnelles de son activité.','En vigueur, version 1 du 01/09/2027',c,n,s)
for f in ('sous-traitants-de-piliqi-page-publique','sous-traitants-de-piliqi-page-publique-changement-annonce'):
    s=lire(M+f+'.html'); c,n=contenu(s,''); page(M+f+'.html','Sous-traitants de PILIQI','Qui traite des données pour PILIQI, où, et depuis quand.','Qui traite des données pour PILIQI, où, et depuis quand.','En vigueur, version du 03/12/2027',c,n,s)
F='images-module-1d/images-module-25-E25.5-aide-et-contact-formulaire.html'; s=lire(F)
ch=re.findall(r'<div class="p21-champ"><span class="lib">(.*?)</span><div class="val">(.*?)</div>(?:<span class="aide">(.*?)</span>)?</div>',s); et=re.findall(r'<b>(.*?)</b><span class="t">(.*?)</span>',s); assert len(ch)==6 and len(et)==5
css='<style>.demande{display:grid;gap:18px;max-width:640px}.demande label{display:grid;gap:6px;font-weight:640;font-size:16px}.demande input,.demande select{font:inherit;font-weight:400;height:50px;border:1.5px solid var(--bord);border-radius:12px;padding:0 14px;background:var(--surface);color:var(--encre);width:100%}.demande small{font-weight:400;font-size:14.5px}.depot{border:1.5px dashed var(--bord);border-radius:12px;padding:16px;font-weight:400}.recue{border-radius:14px;padding:16px 18px;background:#eef0fe;color:#312e81}.etapes-demande{display:grid;gap:14px;padding:0;margin:0;list-style:none;counter-reset:e}.etapes-demande li{counter-increment:e;display:grid;grid-template-columns:36px minmax(0,1fr);gap:12px}.etapes-demande li::before{content:counter(e);width:32px;height:32px;border-radius:50%;background:#4f46e5;color:#fff;display:grid;place-items:center;font-weight:640}.etapes-demande span{display:block}</style>'
def champ(i,l,v,h):
    k=f'd{i}'; h=f'<small>{h}</small>' if h else ''
    if l=='Pièces': return f'<div><b style="font-weight:640">Pièces</b><div class="depot">{v}</div>{h}</div>'
    if l.startswith(('Nature','Compte')): return f'<label for="{k}">{l}<select id="{k}"><option>{v}</option></select>{h}</label>'
    return f'<label for="{k}">{l}<input id="{k}" value="{v}">{h}</label>'
corps=css+'<section id="demande"><h2>Votre demande</h2><form class="demande" onsubmit="return false">'+''.join(champ(i,*x) for i,x in enumerate(ch))+'<button class="bouton" type="submit" style="justify-self:start;border:0;background:#4f46e5;color:#fff;cursor:pointer">Envoyer la demande</button></form></section><section id="reponse"><h2>Après l’envoi</h2><p class="recue">Votre demande est reçue. L’éditeur l’examine sous dix jours.</p><p>Cette réponse est la même, que le SIREN soit inscrit ou non.</p></section><section id="suite"><h2>Ce qui se passe ensuite</h2><ol class="etapes-demande">'+''.join(f'<li><div><b>{b}</b><span>{t}</span></div></li>' for b,t in et)+'</ol></section>'
page(F,'Demander la récupération ou le transfert','Retrouver l’accès au compte du propriétaire, ou transférer la propriété.','Le compte du propriétaire est perdu, ou le dirigeant a changé : l’éditeur vérifie votre demande, puis écrit au représentant légal.','',corps,'<a href="#demande">Votre demande</a><a href="#reponse">Après l’envoi</a><a href="#suite">Ce qui se passe ensuite</a>',s)

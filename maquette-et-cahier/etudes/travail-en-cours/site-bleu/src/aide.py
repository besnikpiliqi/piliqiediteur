"""Écrit les trois pages SP14 depuis src/questions.json (l'aide publique, écrite par questions/public.py). python3 -I src/aide.py, puis construire.py SP14.
Une réponse : id (son adresse, ne change jamais), rubrique, q, r (paragraphes), pas (étapes), mots (de recherche), lien, regles (les règles qui la prouvent, jamais affichées), ou html (texte repris tel quel)."""
import json,os,html
D=os.path.dirname(os.path.abspath(__file__))+'/'; Q=json.load(open(D+'questions.json',encoding='utf-8')); E=lambda s:html.escape(s,quote=False); A=lambda s:html.escape(s)
IC={'decouvrir':'eclair','inscription':'signature','abonnement':'percent','acces':'cadenas','metiers':'outils','caisse':'caisse','paiement':'banque','electronique':'nuage','tva':'calcul','comptable':'livre','donnees':'dossier'}
CSS='''.recherche{margin-top:32px;max-width:660px}.recherche label{display:block;font-weight:640;margin-bottom:9px}.recherche .c{position:relative}.recherche .c svg{position:absolute;left:19px;top:19px;width:24px;height:24px;color:#4338ca}.recherche input{width:100%;font:560 19px/1.2 "PILIQI Inter","PILIQI repli",sans-serif;padding:19px 20px 19px 56px;border:0;border-radius:18px;background:#fff;color:#15133b;box-shadow:var(--grande-ombre)}.recherche input::placeholder{color:#6b698f}.recherche input:focus-visible{outline:4px solid var(--soleil)}.recherche small{display:block;margin-top:11px;font-size:15px;color:#fff}
.aide{display:grid;grid-template-columns:270px minmax(0,1fr);gap:clamp(28px,4.5vw,64px);align-items:start}.aide.cherche{grid-template-columns:minmax(0,880px)}.aide.cherche .rubs,.aide.cherche .toutes{display:none}
.rubs{position:sticky;top:92px;display:grid;gap:2px}.rubs a{display:flex;align-items:center;gap:11px;padding:8px 12px;border-radius:12px;color:var(--encre);font-weight:580;font-size:16px;text-decoration:none}.rubs a:hover{background:var(--pale-2);color:var(--lien)}.rubs svg{flex:none;width:21px;height:21px;color:var(--lien)}
.toutes{display:grid;gap:clamp(40px,5vw,60px);min-width:0}.toutes section{scroll-margin-top:92px;min-width:0}.toutes h2{font-size:clamp(25px,2.7vw,33px);letter-spacing:-.015em;display:flex;align-items:center;gap:14px}.toutes h2 svg{flex:none;width:46px;height:46px;padding:11px;border-radius:14px;background:var(--pale-2);color:var(--lien)}
.aide .questions{margin-top:18px}.aide details{scroll-margin-top:92px}.aide details ol{counter-reset:e;display:grid;gap:9px}.aide details ol li{counter-increment:e;position:relative;padding-left:38px}.aide details ol li::before{content:counter(e);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:9px;background:var(--pale-2);color:var(--lien);display:grid;place-items:center;font:720 15px/1 var(--titre)}
.trouve h2{font-size:clamp(24px,2.6vw,32px)}.trouve .rien p{margin-top:12px;max-width:60ch}.trouve .rien .bouton{margin-top:22px}.effacer{margin-top:10px;font:600 16px/1.3 "PILIQI Inter","PILIQI repli",sans-serif;background:none;border:0;padding:8px 0;color:var(--lien);text-decoration:underline;text-underline-offset:4px;cursor:pointer}
@media (max-width:1000px){.aide{grid-template-columns:minmax(0,1fr)}.rubs{position:static;display:flex;flex-wrap:wrap;gap:8px}.rubs a{background:var(--pale-2);color:var(--lien);padding:9px 14px;font-size:15px}.rubs svg{width:18px;height:18px}}'''
JS=r'''<script>
(function(){
var aide=document.querySelector('.aide'),champ=document.getElementById('rech'),etat=document.getElementById('trouve');if(!aide||!champ)return;
var vides=' comment pourquoi quand est ce cet cette que qu qui quoi quel quelle quels quelles combien je tu il elle on nous vous ils me m moi se s si mon ma mes ton votre vos notre nos son sa ses le la les l un une des du de d a au aux en et ou y pour par sur dans avec c ca j t n ne pas plus tout tous faire fais fait faut puis peux peut pouvoir dois doit ai as avoir suis sont etre veux veut voudrais aimerais svp bonjour merci piliqi ';
function plat(t){return t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/œ/g,'oe').replace(/[^a-z0-9]+/g,' ').trim()}
function mots(t){return plat(t).split(' ').filter(Boolean)}
var liste=[].map.call(aide.querySelectorAll('details'),function(d,i){return{d:d,p:d.parentNode,i:i,q:mots(d.querySelector('summary').textContent),m:mots(d.dataset.mots||''),r:mots(d.querySelector('div').textContent)}});
function va(cles,m){var c=m.length>5?m.slice(0,6):m.length<5?m:m.replace(/[sx]$/,'').replace(/e[rz]$/,'e'),v=0;cles.forEach(function(x){if(x==m||x.replace(/[sx]$/,'')==c)v=2;else if(!v&&m.length>2&&x.indexOf(c)==0)v=1});return v}
function range(){liste.forEach(function(x){x.p.appendChild(x.d)})}
function cherche(){
 var dit=champ.value.trim(),tous=mots(dit),m=tous.filter(function(x){return vides.indexOf(' '+x+' ')<0&&(x.length>1||x=='z')});if(!m.length&&tous.indexOf('avoir')>=0)m=['avoir'];
 range();etat.hidden=!m.length;aide.classList.toggle('cherche',!!m.length);if(!m.length){liste.forEach(function(x){x.d.open=false});return}
 var t=liste.map(function(x){var n=0,s=0;m.forEach(function(w){var v=Math.max(va(x.q,w)*4,va(x.m,w)*3,va(x.r,w));if(v){n++;s+=v}});return{x:x,n:n,s:s}}).filter(function(o){return o.n*2>=m.length&&o.n>0});
 var haut=t.reduce(function(a,o){return Math.max(a,o.n)},0),b=t.filter(function(o){return o.n==haut});if(b.length<3)b=b.concat(t.filter(function(o){return o.n==haut-1&&o.n>0}));
 b.sort(function(a,c){return c.s-a.s||c.n-a.n||a.x.i-c.x.i});b=b.filter(function(o){return o.s*3>=b[0].s}).slice(0,8);
 var ou=etat.querySelector('.questions');ou.replaceChildren.apply(ou,b.map(function(o){return o.x.d}));b.forEach(function(o,i){o.x.d.open=i==0});
 etat.querySelector('h2').textContent=b.length?(b.length==1?'Une réponse':b.length+' réponses')+' pour «\u00a0'+dit+'\u00a0»':'Aucune réponse pour «\u00a0'+dit+'\u00a0»';
 etat.querySelector('.rien').hidden=!!b.length;
}
function ouvre(){var d=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(d&&d.tagName=='DETAILS'){if(champ.value){champ.value='';cherche()}d.open=true;d.scrollIntoView()}}
champ.addEventListener('input',cherche);etat.querySelector('.effacer').addEventListener('click',function(){champ.value='';cherche();champ.focus()});
window.addEventListener('hashchange',ouvre);if(champ.value)cherche();ouvre();
})();
</script>'''
def reponse(x):
    if 'html' in x: return x['html']
    o=''.join(f'<p>{E(p)}</p>' for p in x['r'])
    if x['pas']: o+='<ol>'+''.join(f'<li>{E(p)}</li>' for p in x['pas'])+'</ol>'
    if x['lien']: o+=f'<p><a href="{x["lien"]["href"]}">{E(x["lien"]["texte"])}</a></p>'
    return o
def haut(titre,texte,val='',chercher=True):
    c=f'<div class="recherche" role="search"><label for="rech">Votre question</label><div class="c">[[i:loupe]]<input type="search" id="rech" name="q"{val} placeholder="Un mot ou une question" autocomplete="off"></div><small>La recherche se fait dans votre navigateur : rien n’est envoyé à PILIQI.</small></div>' if chercher else ''
    return f'<section class="haut page"><div class="cadre"><h1 style="max-width:20ch">{titre}</h1><p>{texte}</p>{c}</div></section>'
BAS='<section class="bande appel"><div class="cadre"><div><h2>Vous ne trouvez pas ?</h2><p>Vous utilisez déjà PILIQI ? Une aide complète, page par page, vous attend dans le logiciel : le menu de votre compte, puis « Aide et contact ». La réponse manque encore ? Écrivez à l’éditeur.</p></div><div class="gestes"><a class="bouton b-blanc" href="SP10-aide-et-contact.html#coordonnees">Écrire à l’éditeur</a></div></div></section>'
R=Q['rubriques']; par={k:[x for x in Q['questions'] if x['rubrique']==k] for k,_ in R}
menu=lambda b='':'<nav class="rubs" aria-label="Rubriques de l’aide">'+''.join(f'<a href="{b}#{k}">[[i:{IC[k]}]]{E(t)}</a>' for k,t in R)+'</nav>'
corps='<section class="bande"><div class="cadre"><div class="aide">'+menu()+'<div class="trouve" id="trouve" hidden><div role="status"><h2></h2></div><button type="button" class="effacer">Effacer la recherche</button><div class="rien" hidden><p>Essayez un autre mot, plus court, ou écrivez-nous.</p><a class="bouton b-bleu" href="SP10-aide-et-contact.html#coordonnees">Écrire à l’éditeur</a></div><div class="questions"></div></div><div class="toutes">'+''.join(f'<section id="{k}"><h2>[[i:{IC[k]}]]{E(t)}</h2><div class="questions">'+''.join(f'\n<details id="{x["id"]}"'+(f' data-mots="{A(" ".join(x["mots"]))}"' if x.get('mots') else '')+f'><summary>{E(x["q"])}</summary><div>{reponse(x)}</div></details>' for x in par[k])+'</div></section>' for k,t in R)+'</div></div></div></section>'
P=D+'pages/SP14-aide'; T='Une question ? La réponse est ici'; S='Tout ce que l’on se demande avant de s’inscrire, ou quand on ne peut plus entrer.'
def ecrit(n,tete,s): open(P+n+'.html','w',encoding='utf-8').write(tete+'\n<style>\n'+CSS+'\n</style>\n'+s+'\n'+BAS+'\n')
ecrit('','Aide | Les questions que l’on se pose avant de s’inscrire à PILIQI, et leurs réponses.',haut(T,S)+'\n'+corps+'\n'+JS)
ecrit('-recherche-sans-reponse','Aide, recherche sans réponse | Aucune réponse de l’aide ne convient à cette recherche.',haut(T,S,' value="xyz"')+'\n'+corps+'\n'+JS)
ecrit('-page-introuvable','Aide, page introuvable | Cette page d’aide n’existe pas.',haut('Cette page d’aide n’existe pas','Elle a peut-être été déplacée. Choisissez une rubrique, ou <a style="color:#fff" href="SP14-aide.html">cherchez dans toute l’aide</a>.',chercher=False)+'\n<section class="bande"><div class="cadre">'+menu('SP14-aide.html').replace('class="rubs"','class="rubs" style="position:static;display:flex;flex-wrap:wrap;gap:10px"')+'</div></section>')
print(len(Q['questions']),'réponses,',{k:len(v) for k,v in par.items()})

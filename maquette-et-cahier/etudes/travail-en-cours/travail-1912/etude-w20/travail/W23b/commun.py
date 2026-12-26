import re, json, html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
AV=W+'W23b/avant/'
ICO=json.load(open(W+'W23/icones.json',encoding='utf-8'))
ORI=open(W+'W23b/origine-mois.html',encoding='utf-8').read()
def ico(n,size=16):
    s=ICO[n]
    return s.replace('width="20" height="20"','width="%d" height="%d"'%(size,size))
def svg_from(t,start_marker_path,size):
    m=re.search(r'<svg class="i"[^>]*><path d="'+re.escape(start_marker_path)+r'[^"]*"/></svg>',t)
    return m.group(0).replace('width="20" height="20"','width="%d" height="%d"'%(size,size)).replace('width="18" height="18"','width="%d" height="%d"'%(size,size))
# store (origine de la vue Mois par mois)
_m=re.search(r'<span class="cpt-mic">(<svg.*?</svg>)</span>',ORI,re.S)
ICO['store']=_m.group(1).replace('></path>','/>')
NB='\u202f'; NBSP='\u00a0'
def eur(c,signe=False):
    neg=c<0; c=abs(c); e,ct=divmod(c,100)
    s=f'{e:,}'.replace(',',NB)+f',{ct:02d}'+NBSP+'€'
    return ('\u2212'+s) if neg else s
def bulle(texte,label,vers_gauche=False):
    cl='bulle-i bulle-i--vers-la-gauche' if vers_gauche else 'bulle-i'
    return f'<details class="{cl}"><summary class="bulle-i__bouton" aria-label="Explication : {label}">i</summary><div class="bulle-i__texte" role="note"><p>{texte}</p></div></details>'
def corrige_li():
    return '<li><b>Corrigé le 20/12/2026</b> · disposition de l’écran d’origine reprise, avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23).</li>'
def ajoute_style(t,css,sid='w23b'):
    i=t.index('</head>')
    return t[:i]+f'<style id="{sid}">\n{css}\n</style>'+t[i:]
def met_bande(t,remplacements,debut_li):
    a=t.index('<ul class="annotation__liste">')+len('<ul class="annotation__liste">')
    t=t[:a]+corrige_li()+t[a:]
    for old,new in remplacements:
        assert t.count(old)==1,old
        t=t.replace(old,new)
    return t
CSS_COMMUN='''
.cpt-num{color:var(--m1-accent-texte)}
.cpt-pg{display:grid;gap:16px;min-width:0}
.cpt-t{font-size:13px}
.cpt-t th,.cpt-t td{padding-left:6px;padding-right:6px}
.cpt-t td.e{white-space:normal;min-width:0}
.cpt-t td.w{min-width:84px}
.cpt-t td.l{white-space:normal;min-width:112px}
.cpt-t td.l .petit13{font-size:12px;line-height:16px}
.cpt-t .cpt-num{font-size:12.5px}
.cpt-t .code13{min-width:0;padding:0 6px;font-size:11.5px;white-space:nowrap}
.cpt-hd2 h3 .code13{margin-left:2px}
.cpt-tauxs{display:grid;gap:8px;padding-top:12px;border-top:1px solid var(--ln)}
.cpt-pg>.cpt-card+.cpt-card{margin-top:0}
.cpt-k .s{color:var(--tx2)}
.cpt-k .l .bulle-i{margin-left:2px}
.cpt-etab .cpt-r.ro{width:100%}
.cpt-tauxs .terr{font:700 12px/16px var(--f-b);letter-spacing:.04em;text-transform:uppercase;color:var(--tx2)}
.cpt-plus .bouton,.cpt-plus .fi-btn{flex:none}
@media (min-width:641px){.cpt-ks{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:640px){
.cpt-ks{grid-template-columns:repeat(2,minmax(0,1fr))}
.cpt-t.fiches,.cpt-t.fiches tbody,.cpt-t.fiches tfoot,.cpt-t.fiches tr,.cpt-t.fiches td{display:block;width:100%;min-width:0}
.cpt-t.fiches thead{display:none}
.cpt-t.fiches tbody tr{padding:8px 0;border-bottom:1px solid var(--ln)}
.cpt-t.fiches td{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:3px 0;border:0;text-align:right;white-space:normal}
.cpt-t.fiches td::before{content:attr(data-l);flex:none;color:var(--tx2);font-weight:600;text-align:left}
.cpt-t.fiches td.t0::before{content:none}
.cpt-t.fiches td.l>span{text-align:right}
.cpt-t.fiches tbody tr:hover td{background:none}
.cpt-t.fiches tfoot tr{padding:8px 0}
.cpt-t.fiches tfoot td{background:none}
.cpt-plus{flex-wrap:wrap}
}
'''

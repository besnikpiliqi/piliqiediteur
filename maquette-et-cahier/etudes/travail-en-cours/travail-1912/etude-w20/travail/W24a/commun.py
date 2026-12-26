import re, json, html
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
AV=W+'W24a/avant/'
ICO=json.load(open(W+'W23/icones.json',encoding='utf-8'))
def ico(n,size=16):
    return ICO[n].replace('width="20" height="20"','width="%d" height="%d"'%(size,size))
def resize(svg,size):
    m=re.match(r'<svg[^>]*>',svg)
    tag=re.sub(r'\b(width|height)="\d+"',lambda x:'%s="%d"'%(x.group(1),size),m.group(0))
    return (tag+svg[m.end():]).replace('></path>','/>')
def svg_from(t,start_marker_path,size):
    m=re.search(r'<svg[^>]*>(?:(?!</svg>).)*?<path d="'+re.escape(start_marker_path)+r'.*?</svg>',t,re.S)
    return resize(m.group(0),size)
def bulle(texte,label,vers_gauche=False):
    cl='bulle-i bulle-i--vers-la-gauche' if vers_gauche else 'bulle-i'
    return f'<details class="{cl}"><summary class="bulle-i__bouton" aria-label="Explication : {label}">i</summary><div class="bulle-i__texte" role="note"><p>{texte}</p></div></details>'
LI_VUE='<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran d’origine reprise, avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23).</li>'
LI_FOND='<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page %s refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (cabinet-hors-des-etablissements.md l. 23).</li>'
def ajoute_style(t,css,sid='w24a'):
    assert t.count('</head>')==1
    i=t.index('</head>')
    return t[:i]+f'<style id="{sid}">\n{css}\n</style>'+t[i:]
def met_bande(t,li,remplacements):
    k='<ul class="annotation__liste">'
    assert t.count(k)==1
    a=t.index(k)+len(k)
    t=t[:a]+li+t[a:]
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
.cpt-etab .cpt-r.ro{width:100%}
.cpt-tauxs .terr{font:700 12px/16px var(--f-b);letter-spacing:.04em;text-transform:uppercase;color:var(--tx2)}
.cpt-plus .bouton,.cpt-plus .fi-btn{flex:none}
@media (max-width:640px){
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
/* ajouts de W24a */
.cpt-pc{display:grid;gap:2px;justify-items:start}
.cpt-pc .petit13{font-size:12px;line-height:16px}
.cpt-t td .pastille{white-space:normal}
.cx-seg button.ferme,.cx-seg button.ferme:hover{color:var(--tx2);background:transparent;box-shadow:none;cursor:default}
.cx-seg button.ferme .i{opacity:.7}
.cx-seg button.ferme .n{color:var(--tx2)}
.cpt-tys{display:flex;flex-wrap:wrap;gap:6px}
.cpt-ty.on{color:var(--m1-accent-texte);font-weight:600}
.cpt-vide .cpt-vt{display:grid;gap:2px;color:var(--tx2)}
.cpt-vide .cpt-vt b{color:var(--tx);font-weight:600}
.cpt-vide{color:var(--tx2)}
.cpt-vide .i{flex:none;color:var(--tx2)}
.cpt-tks{display:grid;gap:8px;padding-top:12px;border-top:1px solid var(--ln)}
.cpt-tks p{margin:0}
.cpt-tkl{list-style:none;margin:0;padding:0;display:grid}
.cpt-tkl li{display:grid;grid-template-columns:minmax(0,200px) 56px 90px minmax(0,1fr);gap:12px;align-items:center;padding:8px 0;border-top:1px solid var(--ln);font-size:13px}
.cpt-tkl li:first-child{border-top:0}
.cpt-tkl .m{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.cpt-tkl .petit13{color:var(--tx2)}
@media (max-width:640px){.cpt-tkl li{grid-template-columns:minmax(0,1fr) auto auto;gap:2px 12px}.cpt-tkl li .petit13{grid-column:1/-1}}
'''

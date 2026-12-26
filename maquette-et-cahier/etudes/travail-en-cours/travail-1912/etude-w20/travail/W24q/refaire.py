import sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-14/'
PAGES=['R14.1-journal-ventes','R14.1-fenetre-cloture-de-caisse','R14.1-fenetre-facture','R14.1-fenetre-poser-une-question-cloture','R14.1-fenetre-ticket','R14.1-fenetre-ventes-au-comptoir','R14.1-societe-suspendue']
CSS='''
@media (min-width:641px){
.cpt-t.fiches{font-size:13px}
.cpt-t.fiches th,.cpt-t.fiches td{padding-left:6px;padding-right:6px}
.cpt-t.fiches th{white-space:normal;vertical-align:bottom;line-height:1.25;font-size:12px}
.cpt-t.fiches td.l{min-width:0;max-width:150px}
.cpt-t.fiches td.w{min-width:0;max-width:110px}
.cpt-t.fiches td.e{min-width:0;max-width:96px}
.cpt-t.fiches .cpt-num{font-size:12px}
.cpt-t.fiches .code13{padding:0 5px;font-size:11px}
}
'''
for n in PAGES:
    t=open(EC+n+'.html',encoding='utf-8').read()
    assert 'id="w24q"' not in t
    assert t.count('</head>')==1
    i=t.index('</head>')
    t=t[:i]+'<style id="w24q">'+CSS+'</style>'+t[i:]
    open(EC+n+'.html','w',encoding='utf-8').write(t)

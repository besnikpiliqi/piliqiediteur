import sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
# feuille du module 6 pour les listes .lx-t (reprise telle quelle de N6.10-paiements, images-module-06)
LX=("/* W29j : le tableau tient à 1 280 px (mêmes règles que la liste vue dans images-module-06), sans couper un mot */\n"
    ".lx-t td.r .lx-v{white-space:nowrap}\n"
    "@media (min-width:641px) and (max-width:1439px){.lx-t{font-size:13px}.lx-t th,.lx-t td{padding-left:6px!important;padding-right:6px!important}.lx-t thead th,.lx-t thead th button{font-size:11px;letter-spacing:0;white-space:normal;overflow-wrap:normal}.lx-t thead th button{gap:2px}.lx-t td:first-child{white-space:nowrap}.lx-t td .lx-num.n{margin-right:0;font-size:12.5px}.lx-t .cx-ph{white-space:normal}.lx-t .lx-mode{gap:4px}}\n")
CX=("/* W29j : le tableau des clients tient à 1 280 px, sans couper un mot */\n"
    "@media (min-width:641px) and (max-width:1439px){.cx-t{font-size:13px}.cx-t th,.cx-t td{padding-left:5px!important;padding-right:5px!important}.cx-t thead th,.cx-t thead th button{font-size:11px;letter-spacing:0;white-space:normal}.cx-t thead th button{gap:2px}.cx-t td.r{white-space:normal}}\n")
PAGES={'N26.20-avoirs-panneau-etablissement-vue-s-haddad-propri':LX,'N26.20-paiements-panneau-etablissement-vue-s-haddad-pro':LX,'N26.20-clients-panneau-etablissement-vue-s-haddad-propr':CX}
def ajoute(s,css):
    h=s.find('</head>'); assert h>0
    i=s.rfind('</style>',0,h); assert i>0
    return s[:i]+css+s[i:]
if __name__=='__main__':
    dest=sys.argv[1]
    for n,css in PAGES.items():
        p=EC+'images-module-26/'+n+'.html'
        s=open(p,encoding='utf-8').read()
        assert css not in s
        out=(p if dest=='maquette' else dest+'/'+n+'.html')
        open(out,'w',encoding='utf-8').write(ajoute(s,css))

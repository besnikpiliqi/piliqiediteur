# Corrige, dans le <style> seulement, les alertes de capture que les pages avaient déjà (vérifiées sur leurs copies « avant »).
import re, sys
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
TABLE = ('@media (min-width:641px) and (max-width:1439px){.lx-t{font-size:13px}.lx-t th,.lx-t td{padding-left:6px!important;padding-right:6px!important}'
         '.lx-t thead th,.lx-t thead th button{font-size:11px;letter-spacing:0;white-space:normal}.lx-t thead th button{gap:2px}'
         '.lx-t td .lx-num.n{margin-right:0;font-size:12.5px}.lx-t .cx-ph{white-space:normal}.lx-t .lx-mode{gap:4px}}')
PASTILLES = ('.fi-badge.success{color:var(--ok700)}.fi-badge.warning{color:var(--wa700)}.fi-badge.danger{color:var(--da700)}'
             ':where(:root[data-theme="dark"]) .db-date{color:var(--ac-t)}'
             '@media (prefers-color-scheme:dark){:where(:root:not([data-theme="light"])) .db-date{color:var(--ac-t)}}')
DEPOT = (':root[data-theme="dark"] .fi-file b{color:var(--p400)}'
         '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .fi-file b{color:var(--p400)}}'
         ':where(:root[data-theme="dark"]) .lp-on{background:var(--sf3)}'
         '@media (prefers-color-scheme:dark){:where(:root:not([data-theme="light"])) .lp-on{background:var(--sf3)}}'
         ':where(:root[data-theme="dark"]) .lp-ph-add{color:var(--ac-t)}'
         '@media (prefers-color-scheme:dark){:where(:root:not([data-theme="light"])) .lp-ph-add{color:var(--ac-t)}}')
CAS = {
    'images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr.html': TABLE,
    'images-module-06/N6.10-paiements-etablissement-montreuil-vu-s-haddad-pr.html': TABLE,
    'images-module-11/E11.1-tableau-de-bord-du-proprietaire.html': PASTILLES,
    'images-module-12/E12.6-a-faire-depots.html': PASTILLES,
    'images-module-12/E12.1-nouveau-depot.html': DEPOT,
    'images-module-12/E12.1-nouveau-depot-estimation.html': DEPOT,
}
for c, css in CAS.items():
    s = open(EC + c, encoding='utf-8').read()
    if css in s:
        sys.exit('déjà fait : ' + c)
    k = s.rfind('</style>', 0, s.find('<body'))
    assert k > 0, c
    s = s[:k] + css + s[k:]
    open(EC + c, 'w', encoding='utf-8', newline='').write(s)
    print('ok', c)

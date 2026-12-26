import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
MODELE='images-module-21/E21.2-101-comptes-colonne-paie.html'
FICHE='04:E4.13-101-comptes-portee-et-autorisations-de-societe'
ROLES={'proprietaire':('Propriétaire','primary'),'administrateur':('Administrateur','info'),'responsable':('Responsable','info'),'vendeur':('Vendeur','gray'),'observateur':('Observateur','gray')}
STAT={'actif':('Actif','success'),'suspendu':('Suspendu','warning'),'retire':('Retiré','gray')}
def modele():
    m=lire(MODELE)
    m=strip_marques(m)
    return m
def ligne(c,fiche_svg,prop,uid):
    """c: dict nom, ident (None -> —), role, etabs, paie(bool), statut, surv(list)"""
    rl,rc=ROLES[c['role']]; sl,sc=STAT[c.get('statut','actif')]
    ident=('<span aria-label="Identifiant" class="nombre-fixe">%s</span>'%c['ident']) if c.get('ident') else '<span class="ph">—</span>'
    paie='<span class="fi-badge success">Oui</span>' if c.get('paie') else '<span class="ph">—</span>'
    surv=''
    if prop:
        sv=c.get('surv') or []
        surv='<td class="">%s</td>'%(' '.join('<span class="fi-badge warning">%s</span>'%x for x in sv) if sv else '<span class="ph">—</span>')
    mdp='1' if 'Mot de passe : l’identifiant' in (c.get('surv') or []) else '0'
    return ('<tr %sdata-role="%s" data-s="%s" data-statut="%s" data-uuid="%s"><td class="">%s</td><td class="num rf-auto">%s</td><td class=""><span class="fi-badge %s">%s</span></td>'
            '<td class="">%s</td><td class="">%s</td><td class=""><span class="fi-badge %s">%s</span></td>%s'
            '<td><div class="ra"><button class="fi-lk" data-a="go" data-r=\'{"v":"soc","t":"roles","x":"%s"}\' type="button">%s</button></div></td></tr>')%(
            ('data-mdp="%s" '%mdp) if prop else '',c['role'],(c['nom']+'   '+c['etabs']).lower(),c.get('statut','actif'),uid,c['nom'],ident,rc,rl,c['etabs'],paie,sc,sl,surv,uid,fiche_svg)
def page_comptes(depart,nom_page,dossier,titre_page,societe,comptes,prop,roles_filtre,bande_items,statuts=('Actif','Suspendu','Retiré')):
    s=lire(depart)
    s=strip_marques(s); s=marque_css(s)
    m=modele()
    main=tout_le_main(m)
    inner=main[len('<main class="main" id="main">'):-len('</main>')]
    fiche_svg=re.search(r'<button class="fi-lk"[^>]*>(<svg(?:(?!</svg>).)*</svg>Fiche)</button>',inner,re.S).group(1)
    n=len(comptes)
    inner=rempl(inner,'SAS Mobile Express · 9 comptes','%s · %s'%(societe,('%d comptes'%n) if n>1 else '1 compte'))
    inner=rempl(inner,'<span class="p21-tag">Ajout</span> ','')
    inner=rempl(inner,'<th class="p21-col">','<th class="">')
    # rôles du filtre
    opts=''.join('<option value="%s">%s</option>'%(k,ROLES[k][0]) for k in roles_filtre)
    mm=re.search(r'(<select aria-label="Rôle"[^>]*><option selected="" value="">Tous</option>).*?(</select>)',inner,re.S)
    inner=inner[:mm.start()]+mm.group(1)+opts+mm.group(2)+inner[mm.end():]
    if not prop:
        inner=regsub(inner,r'<div class="acts">.*?</div></header>','</header>')
        inner=regsub(inner,r'<label class="fi-chk">.*?</label>','')
        inner=regsub(inner,r'<th class="rf-tri" tabindex="0" title="Trier">À surveiller</th>','')
    # lignes
    rows=''.join(ligne(c,fiche_svg,prop,c['uuid']) for c in comptes)
    inner=regsub(inner,r'<tbody>.*?</tbody>','<tbody>'+rows+'</tbody>')
    inner=regsub(inner,r'Affichage de 1 à 9 sur 9 résultats','Affichage de 1 à %d sur %d résultats'%(n,n))
    s=titre(s,titre_page)
    s=remplacer_main(s,inner)
    s=allumer(s,'Comptes')
    s=css_si_absent(s,m,[r'\.bulle-i',r'\.pg-filtres',r'\.fi-ta',r'\.fi-chk',r'\.fi-badge',r'\.rf-kbd',r'\.fi-lk',r'\.nombre-fixe',r'\.ph'])
    s=bande(s,bande_items)
    return s

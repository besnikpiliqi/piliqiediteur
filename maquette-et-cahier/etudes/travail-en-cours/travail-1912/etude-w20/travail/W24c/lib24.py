import re, html as H
R = '/tmp/claude-0/s/776445562285/scratchpad/'
EC = R + 'maquette/maquette-et-cahier/en-cours/'
W = R + 'etude-w20/'
T = W + 'travail/W24c/'
TH = '\u202f'
ASIDE = re.compile(r'<aside[^>]*class="annotation".*?</aside>', re.S)

def rd(p): return open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)

def sub(s, old, new, n=1):
    c = s.count(old)
    assert c == n, 'attendu %d occurrence(s), trouvé %d : %r' % (n, c, old[:100])
    return s.replace(old, new)

def eur(x):
    """'1 850,00 €' (n'importe quelles espaces) -> style du modèle : espace fine entre milliers, espace avant €"""
    x = x.replace('\xa0', ' ').replace(TH, ' ').strip()
    m = re.fullmatch(r'(-?\d[\d ]*,\d\d) ?€', x)
    assert m, x
    return m.group(1).replace(' ', TH) + ' €'

def fin_roles(s):
    i = s.index('<p class="roles-ici13">')
    return s.index('</p>', i) + 4

def fin_contenu(s):
    return s.rindex('</div></main>')

# ---- gabarit : l'écran d'origine, tel que la page R14.2-charges-collaboratrice (W23f) le reprend
_col = rd(EC + 'images-module-14/R14.2-charges-collaboratrice.html')
_c = _col[fin_roles(_col):fin_contenu(_col)]
STYLES = _c[:_c.index('<div class="fi-stack">')]
EXTRA_STYLE = '<style>.chx-t thead,.rt>table>thead{overflow:visible}</style>'
EXTRA_ETAB = '<style>.pcl .chx-four{min-width:130px;max-width:210px}.pcl .chx-et{max-width:none;min-width:116px}.pcl .chx-t td.chx-d:not(.pcl-ty){min-width:96px}.pcl .pcl-ty{min-width:100px}.pcl .pcl-ty small{white-space:normal}.pcl .chx-t th:last-child,.pcl .chx-t td:last-child{padding-left:4px}</style>'

def _svg_dans(marque_btn):
    i = _c.index(marque_btn)
    a = _c.index('<svg', i)
    b = _c.index('</svg>', a) + 6
    return _c[a:b]
IC = {
    'dl': _svg_dans('data-a="chetat"'),
    'add': _svg_dans('data-a="chadd" data-d="0633" data-m="cab"><svg'.replace('><svg', '')),
    'types': _svg_dans('data-a="chtypes"'),
    'tyadd': _svg_dans('data-a="chtyadd"'),
    'corr': _svg_dans('data-a="chcorr"'),
    'view': _svg_dans('data-a="chview"'),
    'val': _svg_dans('data-a="chval"'),
    'sc': _svg_dans('data-a="chsc"'),
    'renv': _svg_dans('data-a="chrenv"'),
    'del': _svg_dans('data-a="chdel"'),
}

MOIS = ['Janv.', 'Févr.', 'Mars', 'Avr.', 'Mai', 'Juin', 'Juil.', 'Août', 'Sept.', 'Oct.', 'Nov.', 'Déc.']
MOISL = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
MOISM = ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre', 'Novembre', 'Décembre']
INI = list('JFMAMJJASOND')
SLUG = {'Loyer': 'loyer', 'Électricité': 'electricite', 'Téléphone et internet': 'telephone_internet', 'Assurances': 'assurances',
        'Honoraires': 'honoraires', 'Fournitures': 'fournitures', 'Frais bancaires': 'frais_bancaires', 'Publicité': 'publicite',
        'Transport de marchandises': 'transport_marchandises', 'Abonnements et logiciels': 'abonnements_logiciels', 'Autres': 'autres'}
ETAT = {'✓': ('validee', 'Validée'), '!': ('a_valider', 'À valider'), '↩': ('renvoyee', 'Renvoyée au client'), '◦': ('piece_sans_chiffres', 'Pièce sans chiffres')}

def btn_attrs(d, i, k):
    return 'data-d="%s" data-id="%s" data-k="%s" data-m="cab"' % (d, i, k)

def tuiles(t):
    """t = [(valeur1, sous1), (valeur2, sous2), (n_a_valider, sous3), (n_renvoyees, sous4)]"""
    (v1, s1), (v2, s2), (v3, s3), (v4, s4) = t
    c3 = ' pc-wa' if v3 not in ('0', 0) else ''
    c4 = ' pc-da' if v4 not in ('0', 0) else ''
    return ('<dl class="piliqi-charges__tuiles pc-totaux" data-totaux-de-l-annee="2027">'
            '<div class="piliqi-charges__tuile" data-total="validees"><dt>Charges validées en 2027</dt><dd class="v">%s</dd><dd class="s">%s</dd></div>'
            '<div class="piliqi-charges__tuile" data-total="tva"><dt>TVA récupérée</dt><dd class="v">%s</dd><dd class="s">%s</dd></div>'
            '<div class="piliqi-charges__tuile" data-total="a_valider"><dt>À valider</dt><dd class="v%s">%s</dd><dd class="s">%s</dd></div>'
            '<div class="piliqi-charges__tuile" data-total="renvoyees"><dt>Renvoyées à la société</dt><dd class="v%s">%s</dd><dd class="s">%s</dd></div></dl>'
            % (v1, s1, v2, s2, c3, v3, s3, c4, v4, s4))

def filtres(d, etabs, types_gestes, suppr=False):
    """etabs = [(valeur, libellé, choisi)]"""
    opts = ''.join('<option value="%s"%s>%s</option>' % (v, ' selected=""' if ch else '', l) for v, l, ch in etabs)
    h = ('<div class="pc-filt">\n'
         '    <label class="fi-fld "><span class="lb">Période</span><span class="fi-in "><select data-d="%(d)s" name="per" data-c="chfper"><option value="a2027" selected="">Année 2027</option><option value="a2026">Année 2026</option></select></span></label>\n'
         '    <label class="fi-fld "><span class="lb">Vue</span><span class="fi-in "><select data-d="%(d)s" name="vue" data-c="chfvue"><option value="toutes" selected="">Toutes les charges</option><option value="a_valider">À valider</option><option value="renvoyees">Renvoyées au client</option></select></span></label>\n'
         '    <label class="fi-fld "><span class="lb">Établissement</span><span class="fi-in "><select data-d="%(d)s" name="mg" data-c="chfmg">%(opts)s</select></span></label>\n'
         '    <div class="pc-dl"><button type="button" class="fi-btn gray " data-a="chetat" data-d="%(d)s" data-m="cab">%(dl)s Télécharger</button></div></div>') % dict(d=d, opts=opts, dl=IC['dl'])
    h = h.replace(IC['dl'] + ' Télécharger', IC['dl'] + 'Télécharger')
    h += ('<div class="pc-actions" data-gestes-des-charges=""><button type="button" class="fi-btn  " data-a="chadd" data-d="%s" data-m="cab">%sAjouter une charge</button>' % (d, IC['add']))
    if types_gestes:
        h += ('<button type="button" class="fi-btn gray " data-a="chtypes" data-d="%s" data-m="cab">%sTypes de charge</button>'
              '<button type="button" class="fi-btn gray " data-a="chtyadd" data-d="%s" data-m="cab">%sAjouter un type</button>' % (d, IC['types'], d, IC['tyadd']))
        if suppr:
            h += '<button type="button" class="fi-btn gray " data-a="chtydel" data-d="%s" data-m="cab">%sSupprimer un type</button>' % (d, IC['del'].replace('width="18" height="18"', 'width="20" height="20"'))
    h += '</div>'
    return h

def grille(d, rows):
    """rows = [(libellé, [12 symboles])]"""
    th = '<th class="tl">Type</th>' + ''.join('<th><span class="m4">%s</span><span class="m1" aria-hidden="true">%s</span></th>' % (MOIS[i], INI[i]) for i in range(12))
    body = ''
    for lab, cells in rows:
        sl = SLUG[lab]
        tds = ''
        for i, sy in enumerate(cells):
            if sy in ETAT:
                cl, ti = ETAT[sy]
                tds += ('<td><button type="button" class="piliqi-charges__case piliqi-charges__case--%s" data-a="chcase" data-d="%s" data-m="cab" data-ty="%s" data-ym="2027-%02d" title="%s" aria-label="%s, %s 2027 : %s" data-case="%s">%s</button></td>'
                        % (cl, d, sl, i + 1, ti, lab, MOISL[i], ti, cl, sy))
            else:
                tds += ('<td><button type="button" class="piliqi-charges__rien piliqi-charges__rien--ajout" data-a="chadd" data-d="%s" data-m="cab" data-ty="%s" data-ym="2027-%02d" title="Rien de saisi : ajouter une charge %s, %s 2027" aria-label="%s, %s 2027 : rien de saisi, ajouter une charge">·</button></td>'
                        % (d, sl, i + 1, lab.lower(), MOISL[i], lab, MOISL[i]))
        body += '<tr data-type-de-charge="%s"><td class="tl">%s</td>%s</tr>' % (sl, lab, tds)
    leg = ('<div class="piliqi-charges__legende"><span><span class="piliqi-charges__case piliqi-charges__case--piece_sans_chiffres" aria-hidden="true">◦</span>Pièce sans chiffres</span>'
           '<span><span class="piliqi-charges__case piliqi-charges__case--a_valider" aria-hidden="true">!</span>À valider</span>'
           '<span><span class="piliqi-charges__case piliqi-charges__case--validee" aria-hidden="true">✓</span>Validée</span>'
           '<span><span class="piliqi-charges__case piliqi-charges__case--renvoyee" aria-hidden="true">↩</span>Renvoyée au client</span>'
           '<span><span class="piliqi-charges__rien" aria-hidden="true">·</span>Rien de saisi</span></div>')
    return ('<section class="fi-sec  "><div class="sh2"><div class="tt"><h3>Ce qui est déjà saisi</h3><p>Une case par charge du mois : verte quand elle est validée, orange quand elle attend sa validation, grise quand la pièce est déposée sans ses chiffres, rouge quand elle est renvoyée au client. Cliquez sur une case pour ouvrir ses charges, sur un point pour en ajouter une à ce mois.</p></div></div>'
            '<div class="sb"><div class="pc-grid"><table data-tableau-des-mois=""><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>%s</div></section>' % (th, body, leg))

def geste_view(d, i, k, nom):
    return ('<button type="button" class="chx-ib" data-a="chview" %s aria-label="Voir la pièce : %s" title="Voir la pièce : %s">%s</button>' % (btn_attrs(d, i, k), nom, nom, IC['view']))

def gestes(d, r, role):
    """r = ligne ; role = dict(valide, renvoie, corrige, saisit)"""
    i = r['id']
    if r['etat'] == 'validee':
        k = 'e:%s:%s' % (i, SLUG[r['type']])
        if role['corrige']:
            return '<button type="button" class="fi-btn gray sm" data-a="chcorr" %s>%sCorriger</button>' % (btn_attrs(d, i, k), IC['corr'])
        return geste_view(d, i, k, r['piece'])
    k = 'p:%s' % i
    h = geste_view(d, i, k, r['piece'])
    if role['valide']:
        h += '<button type="button" class="fi-btn success sm" data-a="chval" %s>%sValider</button>' % (btn_attrs(d, i, k), IC['val'])
    if role['saisit']:
        h += '<button type="button" class="chx-ib" data-a="chsc" %s title="Modifier" aria-label="Modifier">%s</button>' % (btn_attrs(d, i, k), IC['sc'])
    if role['renvoie']:
        h += '<button type="button" class="chx-ib danger" data-a="chrenv" %s title="Renvoyer au client" aria-label="Renvoyer au client">%s</button>' % (btn_attrs(d, i, k), IC['renv'])
    if role['saisit']:
        h += '<button type="button" class="chx-ib danger" data-a="chdel" %s title="Supprimer" aria-label="Supprimer">%s</button>' % (btn_attrs(d, i, k), IC['del'])
    return h

def liste(d, rows, role, total, etab_col=False, vide=(11,)):
    puces = ''
    for i in range(12):
        on = (i == 10)
        cl = 'pc-mois-b' + (' on' if on else '') + (' vide' if i in vide else '')
        lab = '%s 2027' % MOISM[i]
        al = lab + (', aucune charge' if i in vide else '')
        ti = lab + (' : aucune charge' if i in vide else '')
        puces += ('<button type="button" class="%s" data-a="chlm" data-d="%s" data-ym="2027-%02d" aria-pressed="%s" aria-label="%s" title="%s">%s</button>'
                  % (cl, d, i + 1, 'true' if on else 'false', al, ti, MOIS[i]))
    th = '<th>État</th><th>Type et date</th><th>Fournisseur et n°</th>' + ('<th>Établissement</th>' if etab_col else '') + '<th class="r">TTC</th><th class="r">TVA déductible</th><th class="chx-a"><span class="sr">Gestes</span></th>'
    body = []
    for r in rows:
        if r['etat'] == 'validee':
            et = '<td class="chx-et"><span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--validee" aria-hidden="true">✓</span>Validée</span><small>Validée par le cabinet</small></td>'
        else:
            et = '<td class="chx-et"><span class="piliqi-charges__etat"><span class="piliqi-charges__case piliqi-charges__case--a_valider" aria-hidden="true">!</span>À valider</span></td>'
        smalls = ''.join('<small>%s</small>' % x for x in r['smalls'])
        ec = '<td class="chx-d" data-l="Établissement">%s</td>' % r['etab'] if etab_col else ''
        body.append('<tr class="chx-r" data-charge="%s">\n    %s\n'
                    '    <td class="chx-d pcl-ty" data-l="Type et date"><b>%s</b><small>Pièce du %s</small></td>\n'
                    '    <td class="chx-four" data-l="Fournisseur et n°"><b>%s</b><small>N° %s</small>%s</td>\n    %s\n'
                    '    <td class="r chx-ttc" data-l="TTC"><b>%s</b></td>\n'
                    '    <td class="r chx-d" data-l="TVA déductible">%s</td>\n'
                    '    <td class="chx-a"><span>%s</span></td>\n  </tr>'
                    % (r['id'], et, r['type'], r['date'], r['four'], r['num'], smalls, ec, eur(r['ttc']), eur(r['tva']), gestes(d, r, role)))
    tf = ('<tfoot><tr><td class="chx-tl" colspan="%d">Total du mois</td><td class="r" data-l="TTC">%s</td><td class="r" data-l="TVA déductible">%s</td><td class="chx-a"></td></tr></tfoot>'
          % (4 if etab_col else 3, eur(total[0]), eur(total[1])))
    return ('<section class="fi-sec  pc-liste" id="liste-des-charges" data-liste-du-mois="2027-11"><div class="sh2"><div class="tt"><h3>Charges de novembre 2027</h3><p>Toutes les charges du mois, type par type, avec leurs gestes. Choisissez le mois ici ; un clic sur une case du tableau le choisit aussi.</p></div></div>'
            '<div class="sb"><div class="pc-mois" role="group" aria-label="Mois de la liste">%s</div><div class="pcl"><div class="chx-tw"><table class="chx-t pcl-t"><thead><tr>%s</tr></thead><tbody>%s</tbody>%s</table></div></div></div></section>'
            % (puces, th, ''.join(body), tf))

def tva(d, tiles, table=None, phrase=None, note=True):
    """tiles = 4 x (valeur, sous-texte) ; table = dict(caption, reelle=[6], estimee=[6]) ; phrase = texte du <p class=pc-calc>"""
    opts = ''.join('<option value="2027-%02d"%s>%s 2027</option>' % (i + 1, ' selected=""' if i == 10 else '', MOISM[i]) for i in range(12))
    h = ('<section class="fi-sec  "><div class="sh2"><div class="tt"><h3>La TVA du mois</h3><p>Telle que votre tableau de bord la compte : les ventes, les achats et les charges validées, puis l’estimation avec les charges à valider.</p></div></div>'
         '<div class="sb"><div class="pc-tvm"><label class="fi-fld "><span class="lb">Mois</span><span class="fi-in "><select data-d="%s" name="tvm" data-c="chftvm">%s</select></span></label></div>' % (d, opts))
    noms = ['TVA collectée', 'TVA déductible', 'TVA du mois (réelle)', 'TVA du mois (estimation)']
    h += '<dl class="piliqi-charges__tuiles">\n    ' + '\n    '.join('<div class="piliqi-charges__tuile"><dt>%s</dt><dd class="v">%s</dd><dd class="s">%s</dd></div>' % (noms[i], eur(tiles[i][0]), tiles[i][1]) for i in range(4)) + '</dl>'
    if table:
        cols = ['TVA collectée', 'TVA déductible', table['colmois'], 'Crédit reporté de la période d’avant', 'TVA à payer', 'Crédit de TVA à reporter']
        def tr(cle, lab, vals):
            return ('<tr data-ligne-du-report="%s"><th scope="row">%s</th>' % (cle, lab)
                    + ''.join('<td class="piliqi-credit__montant" data-l="%s">%s</td>' % (cols[i], eur(vals[i])) for i in range(6)) + '</tr>')
        h += ('<div class="pc-rep"><table><caption>%s</caption><thead><tr><th></th>%s</tr></thead><tbody>\n        %s%s</tbody></table></div>'
              % (table['caption'], ''.join('<th>%s</th>' % c for c in cols), tr('reelle', 'Réelle', table['reelle']), tr('estimee', 'Estimation, avec les charges à valider', table['estimee'])))
    if phrase:
        h += '\n        <p class="pc-calc">%s</p>' % phrase
    if note:
        h += '<p class="pc-note">Sans les remboursements de crédit de TVA demandés : ils se noteront avec l’état de TVA.</p>'
    return h + '</div></section>'

def contenu(d, tuiles_, etabs, types_gestes, grille_rows, rows, role, total, tva_html, etab_col=False, bandeau='', vide=(11,), suppr=False):
    return (STYLES + EXTRA_STYLE + (EXTRA_ETAB if etab_col else '') + bandeau + '<div class="fi-stack">' + tuiles(tuiles_) + filtres(d, etabs, types_gestes, suppr)
            + grille(d, grille_rows) + liste(d, rows, role, total, etab_col, vide) + tva_html + '</div>')

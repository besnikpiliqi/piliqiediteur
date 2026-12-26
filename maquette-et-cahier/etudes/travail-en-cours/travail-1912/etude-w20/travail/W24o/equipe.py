import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24o')
from lib import *

PERS = {'CD': 'Claire D.', 'PR': 'Paul R.', 'IB': 'Inès B.', 'SV': 'Sarah V.', 'ML': 'Marc L.'}
# colonnes : (intitulé de la règle, libellé de l'info-bulle)
COLS = [('Signataire', 'Signataire'), ('Chef de mission', 'Chef de mission'), ('Collaborateur comptable', 'Collaboratrice comptable'),
        ('Assistant', 'Assistante'), ('Consultation', 'Consultation'), ('Gestionnaire de paie', 'Gestionnaire de paie'), ('Juriste', 'Juriste')]
# (code, couleur, nom, état du lien, [signataire, chef, compta, assistant, consultation, paie, juriste])
DOS = [
 ('0427', 'a', 'SAS Atelier Morel', 'Dossier lié', ['CD', 'PR', 'IB', 'SV', None, 'SV', 'ML']),
 ('0512', 'b', 'SARL Hôtel des Tilleuls', 'Dossier lié', ['CD', 'PR', 'IB', None, None, None, 'ML']),
 ('0388', 'c', 'Dr A. K., médecin', 'Demande de lien reçue', ['CD', 'PR', None, None, None, None, None]),
 ('0633', 'd', 'SAS Lebrun Mobile', 'Dossier lié', ['CD', 'PR', 'IB', None, None, None, 'ML']),
 ('0641', 'e', 'SAS Mobile Express', 'Dossier lié', ['PR', 'CD', 'IB', None, None, 'SV', 'ML']),
 ('0655', 'f', 'SARL Troc Multimédia', 'Dossier lié', ['CD', 'PR', 'IB', None, None, 'SV', None]),
 ('0702', 'g', 'SAS Maison Ferrand', 'Dossier lié', ['SANS', 'PR', 'IB', None, None, 'SV', 'ML']),
 ('0719', 'h', 'SARL Boulangerie des Quais', 'Invitation envoyée', ['CD', None, None, None, None, None, None]),
 ('0731', 'i', 'SARL Café Rivoli', 'Lien terminé', ['CD', 'PR', 'IB', None, None, None, None]),
]
STYLE = ('<style id="w24o">'
 '.eq24{table-layout:auto}'
 '.eq24 th,.eq24 td{padding:8px 4px;font-size:13px;line-height:18px;vertical-align:middle}'
 '.eq24 th{white-space:normal;vertical-align:bottom;font-size:12px;line-height:16px}'
 '.eq24 th:first-child,.eq24 td:first-child{padding-left:8px}'
 '.eq24 th:last-child,.eq24 td:last-child{padding-right:8px}'
 '.eq24 .who2{gap:5px;align-items:center;white-space:nowrap}'
 '.eq24 .dos24{display:flex;gap:7px;align-items:flex-start;min-width:128px}'
 '.eq24 .dos24 .dc{margin-top:1px}'
 '.eq24 .dos24 b{font-weight:600}'
 '.eq24 .bouton{min-height:30px;padding:4px 6px;font-size:12.5px;line-height:16px;white-space:normal;text-align:center;width:88px}'
 '.eq24 .pastille{white-space:normal}'
 '@media (max-width:640px){.eq24{min-width:880px}}'
 '</style>')

def cell(code, col_i):
    if code is None: return '<td class="" data-l="%s"><span class="muted">—</span></td>' % COLS[col_i][0]
    if code == 'SANS':
        return '<td class="" data-l="%s"><span class="pastille pastille--danger"><span class="pastille__point"></span>Sans signataire</span></td>' % COLS[col_i][0]
    return ('<td class="" data-l="%s"><span class="who2"><span class="av av-cab xs" title="%s · %s">%s</span> %s</span></td>'
            % (COLS[col_i][0], PERS[code], COLS[col_i][1], code, PERS[code]))

def carte(avec_note):
    th = '<th class="">Dossier</th>' + ''.join('<th class="">%s</th>' % c[0] for c in COLS) + '<th class=""><span class="sr">Équipe du dossier</span></th>'
    body = ''
    for code, col, nom, etat, eq in DOS:
        body += ('<tr class=""><td class="" data-l="Dossier"><span class="dos24"><span class="dc c-%s" title="%s">%s</span><span><b>%s</b><small class="blk">%s</small></span></span></td>' % (col, nom, code, nom, etat)
                 + ''.join(cell(c, i) for i, c in enumerate(eq))
                 + '<td class="" data-l=""><a class="bouton bouton--secondaire" href="#">Équipe du dossier</a></td></tr>')
    h = ('<section class="card "><div class="ch"><h3>Affectation des dossiers</h3></div><div class="tw defile"><table class="t eq24"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div></section>' % (th, body))
    if avec_note:
        h += ('<div class="clair"><span class="clair-k">En clair</span><span>Le client voit dans « Mon cabinet » les personnes affectées à son dossier et leur rôle, avec la qualité vérifiée du signataire. Il ne voit jamais les droits internes ni le temps passé par personne.</span></div>')
    return h

def avec_style(s):
    assert s.count('</head>') == 1
    return s.replace('</head>', STYLE + '</head>', 1)

LIGNE_PRINC = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'
LIGNE_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond suit la disposition de l’écran du modèle, comme la page R13.4-equipes-des-dossiers refaite dans ce lot ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (nouveau-piliqi.md l. 19).</li>'

def bande(s, premiere, remplacements=()):
    m = ASIDE.search(s); a = m.group(0)
    marque = '<ul class="annotation__liste">'
    assert a.count(marque) == 1, a[:300]
    a2 = a.replace(marque, marque + premiere, 1)
    for old, new in remplacements:
        a2 = sub(a2, old, new)
    return s[:m.start()] + a2 + s[m.end():]

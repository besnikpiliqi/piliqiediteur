import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24p')
from lib import *
PRINC = ['images-module-16/R16.7-journal-des-dossiers-proprietaire.html',
         'images-module-16/R16.7-journal-des-dossiers-membre.html',
         'images-module-16/R16.7-journal-des-dossiers-periode-vide.html',
         'images-module-16/N16.1-journal-dossiers-vu-ib-ines-b.html',
         'images-module-16/N16.3-journal-dossiers-vu-sv-sarah-v.html']
ROLE = {'CD': 'Claire D. · Expert-comptable associée', 'IB': 'Inès B. · Collaboratrice comptable',
        'SV': 'Sarah V. · Gestionnaire de paie', 'PR': 'Paul R. · Chef de mission'}
DOS = {'0427': 'Atelier Morel', '0512': 'Hôtel des Tilleuls', '0388': 'Dr A. K.', '0633': 'Lebrun Mobile',
       '0641': 'Mobile Express', '0655': 'Troc Multimédia', '0702': 'Maison Ferrand', '0719': 'Boulangerie des Quais', '0731': 'Café Rivoli'}
LIGNE = re.compile(
 r'<div class="tab13__ligne" role="row"><div data-l="Quand" role="cell"><span class="mono16">(?P<q>.*?)</span></div>'
 r'<div data-l="Qui" role="cell"><span class="tab13__nom"><span class="av13">(?P<ini>.*?)</span><b>(?P<qui>.*?)</b></span></div>'
 r'<div data-l="Dossier" role="cell"><span class="tab13__nom"><span class="dsq (?P<col>c-[a-z])" aria-hidden="true"></span><span class="code13">(?P<code>\d+)</span></span></div>'
 r'<div data-l="Nature" role="cell"><span class="pastille pastille--(?P<ton>[a-z]+)"><span class="pastille__point"></span>(?P<nat>.*?)</span></div>'
 r'<div data-l="Action" role="cell">(?P<act>.*?) <a class="lien-discret" href="#">(?P<lien>.*?)</a></div></div>', re.S)
def li(m):
    ini = m['ini']
    if ini in ROLE:
        av = '<span class="av av-cab sm" title="%s">%s</span>' % (ROLE[ini], ini)
    else:
        av = '<span class="av sm" title="Le client">%s</span>' % ini
    return ('<li>%s<span><b>%s</b> %s<small><span class="dc %s" title="%s">%s</span>'
            '<span class="pastille pastille--%s pastille--petite"><span class="pastille__point"></span>%s</span>'
            '<span>%s</span></small></span><a class="lien-discret" href="#">%s</a></li>'
            % (av, m['qui'], m['act'], m['col'], DOS[m['code']], m['code'], m['ton'], m['nat'], m['q'], m['lien']))
CSS = ('<style id="w24p">'
  '.pile-cartes13 .log{margin-top:2px}'
  '.pile-cartes13 .log li{align-items:center;gap:12px;padding:12px 0;font-size:14.5px;line-height:21px}'
  '.pile-cartes13 .log li > span:nth-child(2){flex:1;min-width:0}'
  '.pile-cartes13 .log li > .av{align-self:flex-start;margin-top:1px}'
  '.pile-cartes13 .log small{flex-wrap:wrap;gap:4px 8px;margin-top:5px;font-size:12.5px}'
  '.pile-cartes13 .log .lien-discret{flex:none;font-size:13.5px;font-weight:600}'
  '.pile-cartes13 .log .pastille--petite{min-height:20px;padding:0 8px;font-size:11.5px;line-height:18px}'
  '.pile-cartes13 .log .log-vide{padding:14px 2px;color:var(--tx2)}'
  '.pile-cartes13 .log .av:not(.av-cab){background:var(--sf3);color:var(--tx2)}'
  '@media (max-width:640px){.pile-cartes13 .log li{flex-wrap:wrap;gap:0 12px}.pile-cartes13 .log li > .lien-discret{flex:1 1 100%;padding:6px 0 0 38px}}'
  '</style>')
for P in PRINC:
    s = rd(AVANT + P)
    a = s.index('<div class="tab13 tab14"') if '<div class="tab13 tab14"' in s else None
    if a is not None:
        BAR = '<div class="barre-outils" style="justify-content:space-between">'
        fin_tab = s.index(BAR, a) if BAR in s[a:] else s.index('</section>', a)
        tab = s[a:fin_tab]
        assert tab.endswith('</div></div>')
        lignes = [m for m in LIGNE.finditer(tab)]
        n_old = tab.count('<div class="tab13__ligne"')
        assert len(lignes) == n_old, (P, len(lignes), n_old)
        rest = LIGNE.sub('', tab[tab.index('role="row">', tab.index('tab13__tete')) + 0:])  # contrôle : il ne reste que les fermetures
        ul = '<ul class="log">' + ''.join(li(m) for m in lignes) + '</ul>'
        out = s[:a] + ul + s[fin_tab:]
    else:
        v = '<p>Aucune action sur vos dossiers entre le 01/03/2027 et le 03/06/2027.</p>'
        assert s.count(v) == 1
        out = s.replace(v, '<ul class="log"><li class="log-vide"><span>Aucune action sur vos dossiers entre le 01/03/2027 et le 03/06/2027.</span></li></ul>')
    out = sub(out, '</head>', CSS + '</head>')
    out = ajoute_ligne(out)
    wr(EC + P, out)
    print(P, 'lignes' , len(lignes) if a is not None else 0)

import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
import b01
NOM=b01.NOM+'-apres'
def faire():
    s=nouvelle(b01.DEP,'Messages de Mon cabinet · fil créé')
    s=nettoie(s)
    if '.marque--nouveau{' not in s: s=ajoute_css(s,CSSM)
    elif '.marque{' not in s: s=ajoute_css(s,'.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}')
    s=bande(s,[nouveau('Messages · fil créé','le fil « %s » créé depuis la fenêtre « Nouveau fil », en tête de « Vos fils », avec le premier message de J. Morel (echanges-cabinet-client.md l. 16)'%b01.SUJ)+'.',
      '<b>Ajout</b> · un fil par sujet : le nouveau fil a son propre sujet et ses propres messages (echanges-cabinet-client.md l. 16).'])
    ok='<div class="sf15-ok" role="status">'+svg(ICO_OK,16)+'<span>Le fil « %s » est créé.</span></div>'%b01.SUJ
    s=une(s,'<section class="card"><div class="ch"><h3>Vos fils</h3>','<section class="card"><div class="ch"><h3>Vos fils</h3>')
    # bandeau de réussite sous le titre de la carte
    s=une(s,'</div></div><ul class="stack" style="list-style:none;margin:0;padding:0"><li class="sf15-fil"><span><b>Tickets de novembre</b>',
          '</div></div>'+ok+'<ul class="stack" style="list-style:none;margin:0;padding:0"><li class="sf15-fil on"><span><b>%s</b> <small>J. Morel : Bonjour, l’acompte de 30 %% a été versé le 20/11…</small></span><span class="sf15-mut">20/12 </span></li><li class="sf15-fil"><span><b>Tickets de novembre</b>'%b01.SUJ)
    s=une(s,'<li class="sf15-fil on"><span><b>Variables de paie de novembre</b>','<li class="sf15-fil"><span><b>Variables de paie de novembre</b>')
    i=s.find('<div class="rqh"'); i=s.rfind('<div',0,i) if False else i
    j=s.find('<form class="cmp"')
    chat=('<div class="rqh" style="justify-content:space-between"><b>%s</b><span><span class="chip info s">Fil ouvert</span></span></div></div>'
      '<div class="chat"><div class="bub me"><span class="av av-soc sm" title="J. Morel · Propriétaire">JM</span><div class="bb2"><div class="bh"><b>J. Morel</b><small>20/12 à 10:12</small></div><p>%s</p></div></div></div>\n')%(b01.SUJ,b01.MSG)
    s=s[:i]+chat+s[j:]
    return s
if __name__=='__main__':
    print(ecrire(b01.DOS,NOM,faire()))

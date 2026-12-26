import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-12'
LP='livre-de-police-et-occasion.md'
DEP='images-module-1d/images-module-12-E12.3-registre-des-objets.html'
IPAD='<b>iPad 9e génération · 64 Go · violet</b>'
def base(titre):
    s=nouvelle(DEP,titre); s=nettoie(s); s=marques(s); return s
def statut(s,chip_html,petit,menu_items):
    # cellule de statut de la ligne de l'iPad
    i=s.find(IPAD); assert i>0
    a=s.find('<td class="" data-l="Statut">',i); b=s.find('</td>',a)+5
    menu=''.join('<button role="menuitem" type="button">%s</button>'%m for m in menu_items)
    gest=re.search(r'<button aria-label="Gestes".*?</button>',s[a:b],re.S).group(0)
    cell=('<td class="" data-l="Statut">'+chip_html+'<small class="blk muted">'+petit+'</small><div style="display:inline-block"><span class="chip warn s">Prix à fixer</span> '+gest+'<div class="lp-menu" role="menu">'+menu+'</div></div></td>')
    return s[:a]+cell+s[b:]
def compteur_atelier(s,n):
    return une(s,'En atelier <span>0</span>','En atelier <span>%d</span>'%n)
def e278():
    NOM='N12.3-registre-objets-objet-mis-atelier'
    s=base('Registre des objets · objet en atelier')
    s=compteur_atelier(s,1)
    s=statut(s,'<span class="chip info s">En atelier</span>','depuis le 03/12',['Réserver','Remettre en vente'])
    s=pose_flash(s,'Objet mis en atelier','iPad 9e génération · 64 Go · violet est en atelier. L’état ne bouge pas le stock : l’objet reste compté.')
    s=bande(s,[nouveau('Registre des objets, un objet mis en atelier','la ligne de l’objet passée « En atelier », le filtre « En atelier » à 1, « Remettre en vente » dans ses gestes (%s l. 77)'%LP)+'.',
      '<b>Ajout</b> · « En atelier » et « Réservé » ne bougent pas le stock : le registre est une vue des produits d’occasion, jamais un second stock (%s l. 77).'%LP])
    print(ecrire(DOS,NOM,s))
def e279():
    NOM='N12.3-registre-objets-objet-reserve'
    s=base('Registre des objets · objet réservé')
    s=statut(s,'<span class="chip info s">Réservé</span>','depuis le 03/12',['Mettre en atelier','Remettre en vente'])
    s=pose_flash(s,'Objet réservé','iPad 9e génération · 64 Go · violet est réservé. L’état ne bouge pas le stock : l’objet reste compté.')
    s=bande(s,[nouveau('Registre des objets, un objet réservé','la ligne de l’objet passée « Réservé », « Remettre en vente » dans ses gestes (%s l. 77)'%LP)+'.',
      '<b>Ajout</b> · « En atelier » et « Réservé » ne bougent pas le stock : le registre est une vue des produits d’occasion, jamais un second stock (%s l. 77).'%LP])
    print(ecrire(DOS,NOM,s))
def e280():
    NOM='N12.3-registre-objets-objet-remis-vente'
    s=base('Registre des objets · objet remis en vente')
    s=statut(s,'<span class="chip ok s">En stock</span>','depuis 7 jours',['Mettre en atelier','Réserver','Remettre en vente'])
    s=pose_flash(s,'Objet remis en vente','iPad 9e génération · 64 Go · violet est de nouveau en vente. L’état ne bouge pas le stock : l’objet n’a jamais cessé d’être compté.')
    s=bande(s,[nouveau('Registre des objets, un objet remis en vente','la ligne de l’objet revenue à « En stock » après « Remettre en vente » (%s l. 77)'%LP)+'.',
      '<b>Ajout</b> · « En atelier » et « Réservé » ne bougent pas le stock : le registre est une vue des produits d’occasion, jamais un second stock (%s l. 77).'%LP])
    print(ecrire(DOS,NOM,s))
if __name__=='__main__':
    e278(); e279(); e280()

import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DOS='images-module-15'
CLAIRE=lire('images-module-15/R15.3-messagerie.html')
SARAH=lire('images-module-15/R15.3-messagerie-gestionnaire-de-paie.html')
def li_paie_0641():
    i=SARAH.find('<ul class="fils15">')+len('<ul class="fils15">')
    j=SARAH.find('</li>',i)+5
    return SARAH[i:j]
def main_messagerie(paul):
    m=main_de(CLAIRE)
    if paul:
        m=une(m,'<ul class="fils15"><li class="on">','<ul class="fils15">'+li_paie_0641()+'<li class="on">')
        m=une(m,'Tous<span class="filtre__nombre">7</span>','Tous<span class="filtre__nombre">8</span>')
        m=une(m,'Non lus<span class="filtre__nombre">4</span>','Non lus<span class="filtre__nombre">5</span>')
        m=une(m,'Mes dossiers<span class="filtre__nombre">7</span>','Mes dossiers<span class="filtre__nombre">8</span>')
    else:
        i=m.find('<li><span class="av13">IB</span><span><span class="sujet">Déclaration du 3e trimestre')
        j=m.find('</li>',i)+5
        m=m[:i]+m[j:]
        m=une(m,'Tous<span class="filtre__nombre">7</span>','Tous<span class="filtre__nombre">6</span>')
        m=une(m,'Mes dossiers<span class="filtre__nombre">7</span>','Mes dossiers<span class="filtre__nombre">6</span>')
    return m
def build(dep,titre,paul,bl):
    s=nouvelle(dep,titre); s=nettoie(s); s=marques(s)
    s=remplace_main(s,main_messagerie(paul))
    s=menu_on(s,'Messagerie')
    s=bande(s,bl)
    return s
N168='N15.1-messagerie-cabinet-vue-paul-r-chef-mission'
N283='N15.1-messagerie-cabinet-vue-marc'
def e168():
    return build('images-module-15/R15.1-echanges-membre-retire.html','Messagerie du cabinet · chef de mission',True,[
     nouveau('Messagerie du cabinet','l’entrée « Messagerie » du menu du cabinet ouverte par Paul R., membre du cabinet : les fils des dossiers où il a un rôle (echanges-cabinet-client.md l. 16 ; equipe-du-cabinet.md l. 47)')+'.',
     '<b>Ajout</b> · seuls les fils de ses dossiers (0427, 0512, 0641, 0655, 0702) : un compte du cabinet ne lit que les fils des dossiers qu’il voit (echanges-cabinet-client.md l. 16).',
     '<b>Ajout</b> · le fil « Paie » du dossier 0641 s’y lit parce que Paul R. en est le signataire ; les fils « Paie » de ses autres dossiers n’y sont ni dans la liste ni dans les nombres, il n’y est que chef de mission (echanges-cabinet-client.md l. 21).',
     '<b>Ajout</b> · « Nouveau fil », « Clore le fil » et la zone d’écriture : tout membre de l’équipe du dossier les a, sauf la consultation (echanges-cabinet-client.md l. 19).'])
def e283():
    return build('images-module-15/R15.1-echanges-consultation.html','Messagerie du cabinet · juriste',False,[
     nouveau('Messagerie du cabinet','l’entrée « Messagerie » du menu du cabinet ouverte par Marc L., membre du cabinet : les fils des dossiers où il a un rôle (echanges-cabinet-client.md l. 16 ; equipe-du-cabinet.md l. 47)')+'.',
     '<b>Ajout</b> · seuls les fils de ses dossiers, où il est juriste (0427, 0512, 0633, 0641, 0702) : aucun fil « Paie », que lisent seulement le gestionnaire de paie et le signataire du dossier (echanges-cabinet-client.md l. 21 ; equipe-du-cabinet.md l. 41).',
     '<b>Ajout</b> · « Nouveau fil », « Clore le fil » et la zone d’écriture : tout membre de l’équipe du dossier les a, sauf la consultation (echanges-cabinet-client.md l. 19).'])
if __name__=='__main__':
    print(ecrire(DOS,N168,e168())); print(ecrire(DOS,N283,e283()))
    base=[('Nouveau fil','affichage'),('Tous','affichage'),('Non lus','affichage'),('Mes dossiers','affichage'),('Dossier : tous','affichage'),('Clore le fil','affichage'),('Joindre des fichiers','affichage'),('Envoyer','affichage')]
    L=[('Nouveau fil','15:R15.3-nouveau-fil'),('Tous','affichage'),('Non lus','affichage'),('Mes dossiers','affichage'),('Dossier : tous','affichage'),('Rechercher un sujet','affichage'),('Clore le fil','15:R15.1-echanges-du-dossier'),('Joindre des fichiers','15:R15.1-joindre-des-fichiers'),('Envoyer','15:R15.3-messagerie')]
    liens(N168,*L); liens(N283,*L)

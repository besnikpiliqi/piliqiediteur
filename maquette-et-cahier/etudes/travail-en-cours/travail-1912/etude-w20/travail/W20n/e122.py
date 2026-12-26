import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DEP='images-module-1d/images-module-23-E23.1-fiche-facture-fenetre-lien-cree.html'
DOS='images-module-23'
NOM='N23.1-fiche-facture-avec-lien-retire-section-paiement'
SEC_DEB='<section class="fi-sec"><div class="sh2"><div class="tt"><h3>Paiement en ligne</h3>'
def faire():
    s=nouvelle(DEP,'Fiche de la facture · lien de paiement retiré')
    s=nettoie(s)
    s=sans_fenetre(s)
    s=marques(s)
    # section « Paiement en ligne »
    t=bloc_txt(s,SEC_DEB)
    t=t.replace(pastille('info','Ouvert'),pastille('neutre','Retiré'))
    t=une(t,'<div><span>Expire le</span><b>19/11/2028</b></div>','<div><span>Retiré le</span><b>03/12/2027 à 09:40 par H. Perrin</b></div>')
    t=une(t,'<div><span>Adresse</span><b><span class="p23-mono">…/payer/b6d1e9a2-…</span></b></div>','')
    t=re.sub(r'<button class="fi-btn gray" type="button"><svg(?:(?!</button>).)*?Retirer le lien</button>','',t,count=1,flags=re.S)
    assert 'Retirer le lien' not in t
    s=remplace_bloc(s,SEC_DEB,t)
    s=pose_flash(s,'Lien de paiement retiré','Le lien n’ouvre plus de page de paiement : un client qui l’ouvre voit « Lien introuvable ». Le geste est inscrit au journal d’audit.')
    s=bande(s,BANDE)
    return s
BANDE=[nouveau('Fiche de la facture, lien retiré','la section « Paiement en ligne » après « Retirer le lien » : état « Retiré », plus d’adresse ni de lien à retirer, les passages passés gardés (integrations-et-paiement-en-ligne.md l. 36)')+'.',
 '<b>Ajout</b> · le lien se ferme « Retiré » par le geste d’un compte autorisé à encaisser dans l’établissement ; le retrait s’inscrit au journal d’audit de la société (integrations-et-paiement-en-ligne.md l. 34 et l. 36).',
 '<b>Ajout</b> · un lien retiré rend la même page « Lien introuvable » ; un nouveau lien reste possible, car le restant dû est positif et le compte branché (integrations-et-paiement-en-ligne.md l. 33 et l. 35).']
if __name__=='__main__':
    p=ecrire(DOS,NOM,faire()); print(p)
    liens(NOM,('Nouveau lien','23:E23.1-fiche-facture-fenetre-nouveau-lien'))

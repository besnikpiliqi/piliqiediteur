import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-23'
CIT='integrations-et-paiement-en-ligne.md'
def e216():
    NOM='N23.7-banque-societe-apres-affectation-versement-strip'
    s=nouvelle('images-module-1d/images-module-23-E23.7-affecter-versement-du-prestataire-attente.html','Banque de la société · versement de Stripe affecté')
    s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    # modèle de ligne affectée
    m=re.search(r'<tr class=""><td class="" data-l="Date">30/11/2027</td><td class="" data-l="Libellé"><b>VIR SEPA Reconditionneur Atlantique · ACH-MTR-2027-000098</b>.*?</tr>',s,re.S)
    assert m
    ligne=m.group(0)
    ligne=ligne.replace('30/11/2027','02/12/2027',1).replace('VIR SEPA Reconditionneur Atlantique · ACH-MTR-2027-000098','VIR SEPA Stripe · VERS-7Q2F-1202').replace('− 1 750,22 €','+ 1 391,46 €').replace('ACH-MTR-2027-000098','VERS-7Q2F-1202')
    assert 'VERS-7Q2F-1202' in ligne and '+ 1 391,46' in ligne
    k=s.find('<tbody><tr class=""><td class="" data-l="Date">02/12/2027</td>'); assert k>0
    s=s[:k]+'<tbody>'+ligne+s[k+len('<tbody>'):]
    s=pose_flash(s,'Versement de Stripe affecté','VERS-7Q2F-1202 : 1 420,06 € de paiements en ligne soldés (5118) et 28,60 € de frais de Stripe mis en attente (4711), motif « Frais de Stripe, facture attendue ». « Contre-passer l’affectation » reste possible sur la ligne.')
    s=bande(s,[nouveau('Banque de la société après l’affectation d’un versement de Stripe','l’opération du versement VERS-7Q2F-1202 passée « Affectée », avec « Contre-passer l’affectation » dans ses gestes (%s l. 48)'%CIT)+'.',
      '<b>Ajout</b> · à l’affectation, le versement se propose : 512 au débit du net, 5118 au crédit des paiements, les frais vers la charge de Stripe saisie par la société, ou en attente en 4711, motif « Frais du prestataire, facture attendue » (%s l. 48).'%CIT,
      '<b>Ajout</b> · l’affectation et sa contre-passation portent chacune un jeton unique, lié à leur contenu, et s’inscrivent au journal d’audit de la société (demandes-repetees.md l. 20).'])
    p=ecrire(DOS,NOM,s); print(p)
if __name__=='__main__': e216()

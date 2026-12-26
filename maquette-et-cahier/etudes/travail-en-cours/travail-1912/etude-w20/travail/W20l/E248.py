import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20l')
from obs import *
def figer(m):
    m=strip_marques(m)
    m=re.sub(r' ?class="ajout--(?:sans-marge|inline)"','',m)
    m=regsub(m,r'<input([^>]*type="checkbox"[^>]*)>',r'<input disabled=""\1>',n=-1) if False else re.sub(r'<input([^>]*type="checkbox"[^>]*)>',r'<input disabled=""\1>',m)
    m=re.sub(r'<input((?:(?!type="checkbox")[^>])*)>',r'<input readonly=""\1>',m)
    m=re.sub(r'<textarea ',r'<textarea readonly="" ',m)
    m=re.sub(r'<button aria-label="Retirer le palier".*?</button>','',m,flags=re.S)
    m=re.sub(r'<button class="fi-btn gray sm" data-a="pradd".*?</button>','',m,flags=re.S)
    m=re.sub(r'<div class="pg-btns">.*?</div>','',m,flags=re.S)
    m=m.replace('<sup aria-hidden="true">*</sup>','').replace(' required=""','')
    return m
CSS='.pg-stack input[readonly],.pg-stack textarea[readonly]{cursor:default}.pg-stack input[disabled]+.sw{opacity:.7}'
for I,ent,src,t,quoi,aj in (
 ('E248','Factures et devis','images-module-07/E7.4-factures-et-devis-validite-et-conditions.html','Factures et devis · vu par un observateur · PILIQI',
  'les réglages « Factures et devis » de l’établissement (délai de paiement, devis à domicile, prix, validité et conditions par défaut) en lecture, sans « Enregistrer »',
  'les champs se lisent sans se changer et « Enregistrer » ne se montre pas : aucune règle ne cache ces réglages à l’observateur : dessinés au plus simple, en lecture seule, comme tout ce qu’il ouvre (comptes-et-equipe.md l. 53).'),
 ('E249','Relances','images-module-07/E7.5-relances-texte-des-paliers.html','Relances · vu par un observateur · PILIQI',
  'les réglages « Relances » de l’établissement (relance automatique, paliers, texte de chaque relance) en lecture, sans « Ajouter », sans retirer un palier et sans « Enregistrer »',
  'les champs se lisent sans se changer, les paliers ne s’ajoutent ni ne se retirent et « Enregistrer » ne se montre pas : aucune règle ne cache ces réglages à l’observateur : dessinés au plus simple, en lecture seule, comme tout ce qu’il ouvre (comptes-et-equipe.md l. 53).')):
    s=base(t,ent)
    s=css_en_plus(s,CSS,'w20l-fige')
    s=remplacer_main(s,figer(main_de(src)))
    fin(I,s,ent,[nouveau(ent+' · vu par un observateur',quoi,'comptes-et-equipe.md l. 53'),ajout(aj)])
lien(nom('E249'),'Voir les relances parties','07:N7.2-envois')
sauver_liens(); print('ok')

import json,re
elems=json.load(open('elements.json'))
txt=open('../a-decider.md').read()
menukeys=re.findall(r'^## `(menu\|[^`]*)`',txt,re.M)
CD,PR,IB,SV,JP=[ [k for k in menukeys if k.split('|')[1].startswith(x)] for x in ('CD','PR','IB','SV','JP')]
def key(ini,lab):
    for k in menukeys:
        c,l=k.split('|')[1:]
        if c.startswith(ini+' ') and l==lab: return k
    raise Exception((ini,lab))
R=[]
def rule(ini,lab,decision,cible,raison):
    r={'cle':key(ini,lab),'decision':decision,'raison':raison}
    if decision=='page': r['cible']=cible
    else: r['cible_hors']=cible
    R.append(r)
IDENT='fiche d’identité du cabinet (même cible que les entrées déjà reliées de la partie)'
# --- Claire D. (propriétaire)
rule('CD','atelier morel','hors','15:R15.1-echanges-du-dossier',"dossier 0427 vu par Claire D. : aucune page de la partie ; « Échanges du dossier » de Claire D., partie 15")
rule('CD','ca cabinet exemple siren','hors','13:R13.5-identite-du-cabinet',"carte du cabinet : identité du cabinet, partie 13")
rule('CD','journal des dossiers','hors','16:R16.7-journal-des-dossiers-proprietaire',"journal des dossiers de la propriétaire, partie 16 (la partie ne montre que celui d'un membre)")
rule('CD','lebrun mobile','hors','16:R16.1-synthese-societe-suspendue',"dossier 0633 vu par Claire D., partie 16")
rule('CD','nouveau dossier','hors','13:R13.3-nouveau-dossier',"fenêtre « Nouveau dossier », partie 13")
rule('CD','portefeuille','hors','16:R16.7-journal-des-dossiers-proprietaire',"« Portefeuille » : aucune page ne le montre ; candidat à relire, comme en partie 24")
rule('CD','règles fiscales veille et mises à jour','hors','03:E3.4-veille-du-cabinet-versions',"veille et mises à jour du cabinet, partie 03")
rule('CD','télécharger les documents','hors','14:R14.4-telecharger-les-documents',"télécharger les documents, propriétaire, partie 14 (la partie ne montre que celui d'un membre)")
rule('CD','échéancier','hors','03:E3.13-echeancier-sans-jour-de-depot',"échéancier du cabinet de Claire D., partie 03 (la partie ne montre que celui d'un membre)")
rule('CD','troc multimédia','hors','14:R14.1-case-close',"dossier 0655 vu par Claire D., partie 14")
rule('CD','café rivoli','page','F26.22-R13.3-dossier-lien-termine',"dossier 0731 au lien terminé de Claire D. : sa page « Équipe du dossier » (l'accueil du dossier ; 4 autres pages du même dossier existent)")
rule('CD','membres et équipes','page','F26.22-R13.4-membres',"onglet « Membres » de Membres et équipes, premier onglet de l'entrée (plusieurs états dessinés)")
# --- Paul R.
rule('PR','ca cabinet exemple siren','hors','13:R13.5-identite-du-cabinet-membre',"carte du cabinet : identité du cabinet vue par un membre, partie 13")
rule('PR','dossiers','hors','13:R13.3-dossiers-membre',"liste des dossiers d'un membre (celle d'Inès B.), partie 13")
rule('PR','dr a. k.','hors','17:R17.2-controles-dossier-bnc',"dossier 0388 vu par Paul R., partie 17")
rule('PR','lebrun mobile','hors','13:N13.4-comptabilite-tenue-dans-piliqi',"dossier 0633 vu par Paul R., partie 13")
rule('PR','membres et équipes','hors','13:R13.4-membres-vue-membre',"Membres et équipes vu par un membre (celui d'Inès B.), partie 13")
rule('PR','portefeuille','hors','16:R16.7-journal-des-dossiers-membre',"« Portefeuille » : aucune page ne le montre ; candidat à relire")
rule('PR','règles fiscales veille et mises à jour','hors','03:E3.4-veille-du-cabinet-versions',"veille et mises à jour du cabinet, partie 03")
rule('PR','troc multimédia','hors','16:R16.1-synthese-tenue-dans-piliqi',"dossier 0655 : synthèse vue par Inès B., partie 16 (aucune page de Paul R.)")
rule('PR','accueil','page','F26.22-R13.2-accueil-chef-de-mission',"accueil de Paul R. (plusieurs états : « À faire » borné au rôle aussi)")
rule('PR','atelier morel','page','F26.22-R16.2-fiche-chef-de-mission',"dossier 0427 vu par Paul R. : la page dont le menu « Mes dossiers » de Paul R. montre l'entrée 0427 active (plusieurs pages du même dossier ; la synthèse est atteinte par les lignes « Ouvrir »)")
# --- Inès B.
rule('IB','accueil','hors','13:R13.2-accueil-chef-de-mission',"accueil du cabinet : aucune page d'Inès B. ; celui d'un chef de mission, partie 13")
rule('IB','ca cabinet exemple siren','hors','13:R13.5-identite-du-cabinet-membre',"carte du cabinet : identité du cabinet vue par un membre, partie 13")
rule('IB','journal des dossiers','hors','16:R16.7-journal-des-dossiers-membre',"journal des dossiers d'un membre, partie 16")
rule('IB','membres et équipes','hors','13:R13.4-membres-vue-membre',"Membres et équipes vu par Inès B., partie 13")
rule('IB','portefeuille','hors','16:R16.7-journal-des-dossiers-membre',"« Portefeuille » : aucune page ne le montre ; candidat à relire")
rule('IB','règles fiscales veille et mises à jour','hors','03:E3.4-veille-du-cabinet-versions',"veille et mises à jour du cabinet, partie 03")
rule('IB','télécharger les documents','hors','14:R14.4-clients-du-membre',"télécharger les documents, clients d'un membre, partie 14")
rule('IB','échéancier','hors','17:R17.5-echeancier-chef-de-mission',"échéancier d'un membre, partie 17")
rule('IB','café rivoli','hors','16:R16.1-synthese-lien-termine',"dossier 0731 vu par Inès B. : synthèse du lien terminé, partie 16")
rule('IB','troc multimédia','page','F26.22-R16.1-synthese-tenue-dans-piliqi',"dossier 0655 vu par Inès B. : sa synthèse, accueil du dossier (plusieurs pages du même dossier)")
# --- Sarah V.
rule('SV','accueil','hors','13:R13.2-accueil-assistante-paie',"accueil de l'assistante de paie, partie 13")
rule('SV','ca cabinet exemple siren','hors','13:R13.5-identite-du-cabinet-membre',"carte du cabinet : identité du cabinet vue par un membre, partie 13")
rule('SV','dossiers','hors','13:R13.3-dossiers-membre',"liste des dossiers d'un membre (celle d'Inès B.), partie 13")
rule('SV','journal des dossiers','hors','16:R16.7-journal-des-dossiers-membre',"journal des dossiers d'un membre, partie 16")
rule('SV','membres et équipes','hors','13:R13.4-membres-vue-membre',"Membres et équipes vu par un membre, partie 13")
rule('SV','portefeuille','hors','16:R16.7-journal-des-dossiers-membre',"« Portefeuille » : aucune page ne le montre ; candidat à relire")
rule('SV','règles fiscales veille et mises à jour','hors','03:E3.4-veille-du-cabinet-versions',"veille et mises à jour du cabinet, partie 03")
rule('SV','télécharger les documents','hors','14:R14.4-aucun-dossier',"télécharger les documents vu par Sarah V., partie 14")
rule('SV','échéancier','hors','17:R17.5-echeancier-gestionnaire-de-paie',"échéancier de la gestionnaire de paie, partie 17")
# --- Jean P.
rule('JP','justificatifs','hors','16:N16.1-pieces-expert-comptable-declare',"justificatifs de l'expert-comptable déclaré (écran « Pièces »), partie 16")
rule('JP','tr troc multimédia siren','hors','14:N14.3-bonjour-expert-comptable',"carte de la société : « Bonjour » de l'expert-comptable déclaré, partie 14")
used={r['cle'] for r in R}
miss=[k for k in menukeys if k not in used]
print('menu non traités:',miss)
dec={'partie':'26b','commencer':'F26.22-R13.1-accueil-proprietaire','regles':R,'elements':elems}
json.dump(dec,open('../decisions.json','w'),ensure_ascii=False,indent=1)
print(len(R),'règles',len(elems),'éléments')

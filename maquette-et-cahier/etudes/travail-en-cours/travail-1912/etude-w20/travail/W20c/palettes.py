import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20c')
from lib import *
M26={'Clients':'26:E26.5-liste-clients-telephone','Devis':'26:E26.5-liste-devis-telephone','Factures':'26:E26.5-liste-factures-telephone','Avoirs':'26:E26.5-liste-avoirs-telephone','Paiements':'26:E26.5-liste-paiements-telephone','Les caisses':'26:E26.5-liste-releves-telephone','Clôtures de caisse':'26:E26.5-liste-clotures-telephone','E-reporting':'26:E26.5-liste-ereporting-telephone','Produits':'26:E26.5-liste-produits-telephone','Services':'26:E26.5-liste-services-telephone','Livre de police':'26:E26.5-liste-police-telephone',
 'Tableau de bord':'26:E26.1-menu-du-compte-etablissement-ferme','Charges de l’établissement':'10:E10.2-charges-etablissement-ferme','Caisse':'12:F12.9-caisse','Ma caisse':'06:E6.6-ma-caisse-especes-a-part'}
CAB={'Accueil':'13:R13.1-accueil-proprietaire','Dossiers':'13:R13.3-dossiers-proprietaire','Portefeuille':'13:N13.6-portefeuille-proprietaire','Juridique':'18:R18.3-juridique-associe-unique-dirigeant','Échéancier':'17:R17.5-echeancier-etats-et-natures','Messagerie':'15:R15.3-messagerie','Nouveau dossier':'13:R13.3-nouveau-dossier','Membres et équipes':'13:R13.4-membres','Identité du cabinet':'13:R13.5-identite-du-cabinet','Vérification':'24:E24.1-verification-validee-abonnement-proprietaire','Télécharger les documents':'14:R14.4-telecharger-les-documents','Honoraires à facturer':'17:N17.5-honoraires-a-facturer-liste','Veille et mises à jour':'03:N3.9-veille-et-mises-a-jour','Journal des dossiers':'16:R16.7-journal-des-dossiers-proprietaire'}
CABM=dict(CAB,**{'Accueil':'13:R13.1-accueil-sans-dossier','Dossiers':'13:R13.3-dossiers-membre','Portefeuille':'16:N16.1-portefeuille-cabinet-entree-menu','Membres et équipes':'13:R13.4-membres-vue-membre','Identité du cabinet':'13:R13.5-identite-du-cabinet-membre','Journal des dossiers':'16:R16.7-journal-des-dossiers-membre'})
EDI={'Tableau de bord':'25:N25.2-tableau-de-bord-administrateur','Sociétés':'25:N25.3-societes-liste','À traiter':'25:N25.7-a-traiter-gestes-a-approuver','Récupérations':'25:N25.9-recuperations-liste','Ouvertures':'25:N25.11-ouvertures-liste','Abonnements':'25:N25.16-vue-du-mois','Attestations':'25:N25.15-attestations-liste','Violations et demandes':'25:N25.17-demandes-liste','Journal de l’éditeur':'25:N25.12-journal-liste','Opérateurs':'25:N25.14-operateurs-liste','Journaux du système':'25:N25.13-journaux-liste','Statistiques':'25:N25.18-statistiques-jour'}
def items_de(s,mode):
    ctx=ctx_nom(s); out=[]
    for g,n in nav_items(s):
        if re.fullmatch(r'\d{4}',n): continue
        if g in ('Dossiers','Mes dossiers'): g=''
        if mode=='edi': sm='Espace de l’éditeur'
        elif mode=='cab': sm=(g+' · ' if g else '')+ctx
        else: sm=(g+' · ' if g else '')+ctx
        out.append((n,sm))
    return out[:12]
def palette(dep,nom,titre_p,compte,mode,carte,rules_extra,titre_ecran):
    s=base(dep,titre_ecran)
    its=items_de(s,mode)
    s=css(s,CSS_PAL)
    s=pose_ov(s,palette_html(its))
    s=fixc(s)
    if mode=='cab': prec='la liste ne montre que les écrans du menu du cabinet : ni dossier, ni personne, ni autre cabinet n’y est cherché ni nommé'
    elif mode=='edi': prec='la liste ne montre que les écrans du menu de l’espace de l’éditeur, sans société ni fiche'
    else: prec='la liste est groupée comme le menu de l’établissement de la session, avec son nom : elle ne nomme aucun autre établissement ni aucune autre société, et ne cherche aucune fiche'
    s=bande(s,[
      nouveau(titre_ecran,'la palette « Rechercher, aller à… » ouverte au-dessus de la page, avec les écrans permis à '+compte,'ecrans.md l. 69 ; isolation-et-lectures.md l. 29'),
      ajout(prec+' (isolation-et-lectures.md l. 29 ; ecrans.md l. 69).'),
      ajout('elle s’ouvre par « Rechercher » ou Ctrl K, sans appel au serveur ; les écrans que le compte n’a pas ne sont pas dans la liste, la première ligne est choisie (ecrans.md l. 69).')]+rules_extra)
    ecrire('images-module-26',nom,s)
    cm={'cab':CAB,'edi':EDI,'etab':M26}[mode] if carte is None else carte
    L=[('Fermer','depart'),('Un écran…','affichage')]
    for n,_ in its:
        c=cm.get(n)
        assert c,(nom,n)
        L.append((n,c))
    liens(nom,*L)
    print(nom,[n for n,_ in its])

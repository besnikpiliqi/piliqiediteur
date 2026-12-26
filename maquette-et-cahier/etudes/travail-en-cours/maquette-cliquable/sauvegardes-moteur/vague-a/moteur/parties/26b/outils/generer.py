import sys,json,re
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur')
import commun
from bs4 import BeautifulSoup
nn='26b'
inv=json.load(open('../inventaire.json'))
pg=commun.galerie(nn)
src,_=commun.sources(nn,pg[1])
PAGES={p['page']:p for p in inv['pages']}
_soups={}
def extr(page):
    if page not in _soups:
        soup=BeautifulSoup(commun.corps_seul(commun.lire_fichier(src[page][1])),'html.parser')
        _soups[page]=commun.extraire(soup)
    return _soups[page]
def ctx(page,i,levels=5,pat=None):
    ex=extr(page); e=ex[i]['el']; node=e; last=''
    for _ in range(levels):
        if node.parent is None or node.parent.name in('body','main'): break
        node=node.parent
        t=commun.norm(node.get_text(' '))
        if pat:
            if re.search(pat,t): return t
        elif len(t)>40 and node is not e: return t
        last=t
    return last
def ini(page):
    return PAGES[page]['compte'].split()[0]
def k(e):
    return e['zone']+'|'+commun.norm(re.sub(r'\d+','',e['libelle'])).lower()+'|'+(e.get('data_a') or '')

ELEM=[]   # décisions d'éléments
def add(page,i,decision,raison,**kw):
    e=[x for x in PAGES[page]['elements'] if x['i']==i][0]
    d={'page':page,'index':i,'libelle':e['libelle'],'decision':decision,'raison':raison}
    d.update(kw); ELEM.append(d)
def P(page,i,cible,raison,plus_proche=False):
    kw={'cible':cible}
    if plus_proche: kw['au_plus_proche']=True
    add(page,i,'page',raison,**kw)
def H(page,i,cible,raison):
    add(page,i,'hors',raison,cible_hors=cible)
def A(page,i,ecran,raison):
    add(page,i,'a_dessiner',raison,ecran=ecran)
def AFF(page,i,raison):
    add(page,i,'affichage',raison)

# ---------- dossiers ----------
def dossier_open(page,i,num,raison_base='ouvre le dossier'):
    r=f"{raison_base} {num} : "
    c=ini(page)
    if num=='0427': P(page,i,'F14.11a-R16.1-synthese-tenue-par-mon-cabinet',r+"synthèse du dossier 0427 de la partie (vue par Paul R.)")
    elif num=='0655': P(page,i,'F26.22-R16.1-synthese-tenue-dans-piliqi',r+"synthèse du dossier 0655 de la partie (vue par Inès B.)")
    elif num=='0388': P(page,i,'F16.10-echanges-dossier-non-relie',r+"seule page du dossier 0388 dessinée dans la partie (onglet Échanges, client non relié) : au plus proche",True)
    elif num=='0731':
        if c=='PR': P(page,i,'F26.22-R17.1-tva-lien-termine',r+"seule page du dossier 0731 vue par Paul R. (onglet TVA) : au plus proche",True)
        else: P(page,i,'F26.22-R15.1-echanges-lien-termine',r+"dossier au lien terminé : page « Échanges au lien terminé » de Claire D. (l'entrée de menu mène à « Équipe du dossier » ; onglet Échanges : au plus proche)",True)
    elif num=='0512': H(page,i,'16:R16.1-synthese-lien-insuffisant',r+"synthèse de l'Hôtel des Tilleuls, partie 16")
    elif num=='0633': H(page,i,'16:R16.1-synthese-societe-suspendue',r+"synthèse de Lebrun Mobile, partie 16")
    elif num=='0641': H(page,i,'16:R16.1-synthese-tenue-hors-de-piliqi',r+"synthèse de Mobile Express, partie 16")
    elif num=='0702': H(page,i,'16:R16.1-synthese-sans-signataire',r+"synthèse de Maison Ferrand sans signataire, partie 16")
    elif num=='0719': H(page,i,'09:F9.4-dossier-du-cabinet-date-de-l-obligation',r+"dossier d'un client invité, partie 09 (même cible que le menu)")
    else: raise Exception(num)

PIECES={'0427':'16:R16.3-pieces-tenue-par-mon-cabinet','0655':'16:R16.3-pieces-tenue-dans-piliqi','0702':'16:R16.3-pieces-sans-signataire'}
JUR={'0427':'18:R18.3-juridique-comptes-approuves','0702':'18:R18.3-juridique-delai-passe','0641':'18:R18.3-juridique-comptes-a-approuver','0512':'18:R18.3-juridique-distribution','0655':'18:R18.3-juridique-associe-unique-dirigeant','0633':'18:R18.3-juridique-comptes-approuves'}
ECH={'0427':{'PR':'15:R15.1-echanges-sans-paie'},}
def num_of(t):
    m=re.search(r'\b0[3-7]\d\d\b',t); return m.group(0) if m else None

def h_ouvrir(page,i):
    t=ctx(page,i,6,r'\b0[3-7]\d\d\b|bulletin|État au|a signé|a validé|a affecté|a préparé|a ouvert|a posé|a figé|a lettré|a télétransmis|€|invitation|Invitation')
    num=num_of(t); c=ini(page)
    # lignes de salariés (paie)
    if page.endswith('R18.2-paie-et-dsn-dsn-a-deposer') and ('€' in t) and ('CDI' in t or 'Président' in t):
        H(page,i,'21:R21.2-222-paie-et-dsn-pieces-d-un-salarie',"pièces d'un salarié (bulletin, ZIP) : écran dessiné en partie 21 pour Sarah V."); return
    if 'État au' in t and 'Arrêté par' in t:
        H(page,i,'16:N16.4-releves-et-continuite',"état de rapprochement arrêté : « Relevés · continuité et états arrêtés », partie 16"); return
    if page=='F26.22-R16.7-journal-des-dossiers-membre':
        if 'lettre de mission' in t: H(page,i,'17:N17.6-lettre-de-mission-envoyer-au-client-et-versions',"ligne du journal « lettre de mission » : l'écran Lettre de mission, partie 17")
        elif 'propositions d’écriture' in t: H(page,i,'16:R16.5-ecritures-brouillards',"ligne du journal « propositions d'écriture validées » : écritures du dossier, partie 16")
        elif 'opérations bancaires' in t: P(page,i,'F14.11a-R23.2-banque-versement-du-prestataire-affecte',"ligne du journal « opérations bancaires affectées » : Banque du dossier 0427, vue par Inès B.",True)
        elif 'clôture' in t and 'caisse' in t: H(page,i,'14:R14.1-journal-clotures',"ligne du journal « clôtures de caisse validées » : clôtures de caisse du dossier, partie 14")
        elif 'DSN' in t and 'préparé' in t: P(page,i,'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',"ligne du journal « DSN préparée » : Paie et DSN du dossier 0427, vue par Sarah V.",True)
        elif 'ouvert le dossier' in t: H(page,i,'13:R13.3-inviter-sur-piliqi',"ligne du journal « invitation à relier l'espace » : fenêtre Inviter sur PILIQI, partie 13")
        elif 'posé au client une question' in t: H(page,i,'14:R14.1-piece-et-questions',"ligne du journal « question posée au client » : pièce et questions, partie 14")
        elif 'figé' in t: H(page,i,'14:R14.1-mois-par-mois',"ligne du journal « mois figé » : Ventes et achats mois par mois, partie 14")
        elif 'lettré' in t: H(page,i,'16:N16.3-lettrage-total',"ligne du journal « compte lettré » : lettrage total, partie 16")
        elif 'télétransmis la TVA' in t: H(page,i,'17:R17.1-tva-teletransmise',"ligne du journal « TVA télétransmise » : TVA télétransmise, partie 17")
        else: raise Exception(t)
        return
    if page=='F26.22-R18.4-juridique-portefeuille-signataire':
        H(page,i,JUR[num],f"« Ouvrir » la ligne du dossier {num} : onglet Juridique de ce dossier, partie 18"); return
    if 'Inviter le Dr A. K.' in t:
        P(page,i,'F16.10-echanges-dossier-non-relie',"inviter le Dr A. K. à relier son espace : dossier 0388 non relié (seule page de ce dossier dans la partie)",True); return
    if 'Déposer la DSN' in t:
        P(page,i,'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',"DSN de novembre du dossier 0427 : Paie et DSN vue par Sarah V. (autre compte du cabinet)"); return
    if 'pièces à traiter' in t:
        c0=PIECES.get(num,'16:R16.3-pieces-tenue-par-mon-cabinet')
        H(page,i,c0,f"pièces à traiter du dossier {num} : « Pièces » du dossier, partie 16"); return
    if 'opérations bancaires à affecter' in t:
        P(page,i,'F14.11a-R23.2-banque-versement-du-prestataire-affecte',f"opérations bancaires du dossier {num} : Banque du dossier 0427 vue par Inès B."+(" (autre dossier : au plus proche)" if num!='0427' else ''),num!='0427'); return
    if 'charges à valider' in t:
        H(page,i,'14:R14.2-charges-collaboratrice',f"charges à valider du dossier {num} : « Charges » du dossier, partie 14"); return
    if 'Préparer la TVA' in t or 'Crédit de TVA' in t:
        P(page,i,'F14.11a-R17.1-tva-preparee',f"TVA du dossier {num} : page TVA du dossier 0427 vue par Paul R."+(" (autre dossier : au plus proche)" if num!='0427' else ''),num!='0427'); return
    if 'Proposer le partage de la banque' in t:
        H(page,i,'16:R16.4-banque-non-partagee',"banque non partagée du dossier 0512 : Banque · non partagée, partie 16"); return
    if 'Programmer l’approbation' in t:
        if c=='CD':
            P(page,i,'F26.22-R18.4-juridique-portefeuille-signataire',f"approbation des comptes du dossier {num} à programmer : « Juridique du portefeuille » de la propriétaire, même compte"); return
        H(page,i,'18:R18.3-juridique-comptes-a-approuver',f"approbation des comptes du dossier {num} : Juridique · comptes à approuver, partie 18"); return
    if 'inventaire de fin d’exercice' in t:
        H(page,i,'17:N17.1-cloture-etape-3-inventaire-et-extournes',"inventaire de fin d'exercice : clôture, étape 3, partie 17"); return
    if re.search(r'lettres? de mission à signer',t):
        H(page,i,'17:R17.4-mission-signataire-lettre-a-signer',"lettres de mission à signer : Mission · signataire, lettre à signer, partie 17"); return
    if 'clôture définitive' in t:
        H(page,i,'17:N17.1-cloture-etape-6-cloture-definitive',"clôture définitive du dossier 0655 : clôture, étape 6, partie 17"); return
    if 'vigilance à revoir' in t:
        A(page,i,'Revue annuelle de la vigilance d’un dossier',"aucune page ne montre la revue de la vigilance"); return
    if 'invitation' in t.lower():
        if 'Boulangerie des Quais' in t: H(page,i,'13:R13.3-inviter-sur-piliqi',"invitation à Boulangerie des Quais qui expire : fenêtre Inviter sur PILIQI (0719), partie 13")
        else: H(page,i,'13:R13.3-inviter-sur-piliqi',"invitation non activée de Garage Dubois : fenêtre Inviter sur PILIQI, partie 13 (autre invitation : au plus proche)")
        return
    if num and re.search(r'établissement|SIREN|Lien terminé|Demande reçue|Invitation envoyée',t):
        dossier_open(page,i,num); return
    raise Exception((page,i,t[:100]))

def h_equipe(page,i):
    t=ctx(page,i,6,r'\b0[3-7]\d\d\b'); num=num_of(t)
    if num=='0702':
        P(page,i,'F26.22-N13.2-equipe-du-dossier',"équipe du dossier 0702 : fenêtre « Équipe du dossier » de Maison Ferrand")
    else:
        P(page,i,'F26.22-N13.2-equipe-du-dossier',f"équipe du dossier {num} : fenêtre « Équipe du dossier » dessinée pour 0702 (autre dossier : au plus proche)",True)

def h_echanges(page,i):
    t=ctx(page,i,6,r'\b0[3-7]\d\d\b'); num=num_of(t); c=ini(page)
    m={'0427':'15:R15.1-echanges-du-dossier' if c=='CD' else '15:R15.1-echanges-sans-paie','0512':'15:R15.1-echanges-consultation','0633':'15:R15.1-echanges-sans-echange','0702':'15:R15.1-echanges-proprietaire-en-lecture'}
    H(page,i,m[num],f"échanges du dossier {num} : « Échanges du dossier », partie 15")

def h_ouvrir_dossier(page,i):
    t=ctx(page,i,6,r'\b0[3-7]\d\d\b'); num=num_of(t)
    if page in('F26.22-R13.2-accueil-chef-de-mission','F26.22-R15.2-a-faire-borne-au-role'):
        H(page,i,'13:N13.2-dossier-sans-signataire-membre',"dossier Maison Ferrand sans signataire vu par un membre : partie 13"); return
    dossier_open(page,i,num,'ouvre le dossier')

# ---------- onglets d'un dossier vus par Inès B. (page banque 0427) ----------
TABS={
 'synthèse':('P','F14.11a-R16.1-synthese-tenue-par-mon-cabinet',"onglet Synthèse du dossier 0427 : page de la partie vue par Paul R."),
 'pièces':('H','16:R16.3-pieces-tenue-par-mon-cabinet',"onglet Pièces du dossier 0427 vu par Inès B., partie 16"),
 'ventes et achats':('P','F26.22-R14.1-mois-par-mois',"onglet Ventes et achats : page « mois par mois » vue par Inès B. (dossier 0633 : au plus proche)"),
 'charges':('H','14:R14.2-charges-collaboratrice',"onglet Charges vu par Inès B., partie 14"),
 'écritures':('H','16:R16.5-ecritures-brouillards',"onglet Écritures du dossier 0427, partie 16"),
 'comptes':('H','16:R16.6-comptes-balance',"onglet Comptes du dossier 0427 vu par Inès B., partie 16"),
 'tva':('P','F14.11a-R17.1-tva-preparee',"onglet TVA du dossier 0427 : page de la partie vue par Paul R."),
 'contrôles':('H','17:R17.2-controles-collaboratrice-comptable',"onglet Contrôles du dossier 0427 vu par Inès B., partie 17"),
 'conseil et is':('H','18:R18.1-conseil-et-is-estimation-preparee',"onglet Conseil et IS du dossier 0427, partie 18"),
 'mission':('H','17:R17.4-mission-collaboratrice-son-temps',"onglet Mission du dossier 0427 vu par Inès B., partie 17"),
 'échanges':('H','15:R15.1-echanges-du-dossier',"onglet Échanges du dossier 0427, partie 15"),
 'banque':None,
}
def h_tab(page,i,lab):
    kind,cible,raison=TABS[lab]
    if kind=='P': P(page,i,cible,raison,'au plus proche' in raison)
    else: H(page,i,cible,raison)

# ---------- boucle sur les éléments à décider ----------
FEN={}
for p in inv['pages']:
    pgname=p['page']
    for e in p['elements']:
        if e['decision']['etat']!='a_decider' or e['zone']=='menu': continue
        K=k(e); i=e['i']; lab=commun.norm(re.sub(r'\d+','',e['libelle'])).lower()
        z=e['zone']
        if K=='contenu|ouvrir|': h_ouvrir(pgname,i)
        elif K=='contenu|équipe du dossier|': h_equipe(pgname,i)
        elif K=='contenu|ouvrir les échanges|': h_echanges(pgname,i)
        elif K=='contenu|ouvrir le compte rendu|': H(pgname,i,'18:R18.2-paie-et-dsn-dsn-deposee',"compte rendu de la DSN d'un mois déjà déposé : Paie et DSN · DSN déposée et notée, partie 18")
        elif K=='contenu|dossiers|':
            if ini(pgname)=='CD': P(pgname,i,'F26.22-R13.3-dossiers-proprietaire',"fil d'Ariane « Dossiers » : liste des dossiers de la propriétaire, même compte")
            elif ini(pgname)=='IB': P(pgname,i,'F26.22-R13.3-dossiers-membre',"fil d'Ariane « Dossiers » : liste des dossiers d'Inès B., même compte")
            else: P(pgname,i,'F26.22-R13.3-dossiers-membre',"fil d'Ariane « Dossiers » : la liste des dossiers n'est dessinée pour un membre que pour Inès B. (autre compte du cabinet)")
        elif K=='contenu|ouvrir le dossier|':
            if pgname=='F26.22-R17.5-echeancier-chef-de-mission':
                t=ctx(pgname,i,4,r'\b0[3-7]\d\d\b'); dossier_open(pgname,i,num_of(t),'échéance du dossier')
            else: h_ouvrir_dossier(pgname,i)
        elif K=='contenu|fiche|':
            if pgname=='F26.22-R13.4-membres':
                t=ctx(pgname,i,3)
                if t.startswith('PR Paul R.'): P(pgname,i,'F26.22-N13.1-fiche-d-un-membre',"fiche de Paul R. : fiche d'un membre de la partie")
                else: P(pgname,i,'F26.22-N13.1-fiche-d-un-membre',"fiche d'un autre membre : seule fiche de membre dessinée (Paul R.), au plus proche",True)
            else: H(pgname,i,'13:R13.3-dossier-equipe-proposee',"onglet Fiche du dossier 0388 (demande de lien reçue) : « Dossier · équipe proposée », partie 13")
        elif K=='contenu|accepter|': H(pgname,i,'13:R13.3-dossier-equipe-proposee',"accepter la demande de lien du Dr A. K. : le dossier avec l'équipe proposée, partie 13")
        elif K=='contenu|refuser|': A(pgname,i,'Refus de la demande de lien du Dr A. K.',"aucune page ne montre le refus d'une demande de lien reçue")
        elif K=='contenu|retirer|': A(pgname,i,'Retrait d’une invitation ou d’une demande de rattachement envoyée',"aucune page ne montre le retrait d'une invitation ou d'une demande")
        elif K=='contenu|déposer les pièces de paie|': H(pgname,i,'18:N18.1-cabinet-deposer-les-pieces-de-paie',"fenêtre « Déposer les pièces de paie du mois », partie 18")
        elif K=='contenu|noter le dépôt de la dsn|': H(pgname,i,'18:N18.2-cabinet-noter-le-depot-de-la-dsn',"fenêtre « Noter le dépôt de la DSN », partie 18")
        elif K=='contenu|mettre fin au lien|': H(pgname,i,'13:R13.3-mettre-fin-au-lien',"fenêtre « Mettre fin au lien », partie 13")
        elif K=='contenu|nouveau membre|': H(pgname,i,'13:R13.4-nouveau-membre',"fenêtre « Nouveau membre », partie 13")
        elif K=='contenu|nouveau dossier|': H(pgname,i,'13:R13.3-nouveau-dossier',"fenêtre « Nouveau dossier », partie 13")
        elif K=='contenu|changer la qualité|': H(pgname,i,'13:N13.1-declarer-la-qualite',"fenêtre « Déclarer la qualité d'un membre », partie 13")
        elif K=='contenu|suspendre|': H(pgname,i,'13:N13.1-fiche-membre-suspendu',"fiche d'un membre suspendu, partie 13")
        elif K=='contenu|redonner l’accès|': P(pgname,i,'F26.22-N13.1-fiche-d-un-membre',"accès redonné : la fiche du membre redevenue active (Paul R.)")
        elif K=='contenu|retirer du cabinet|': P(pgname,i,'F26.22-N13.3-retirer-un-membre',"fenêtre « Retirer Paul R. · ses rôles à reprendre »")
        elif K=='contenu|retour aux membres|': P(pgname,i,'F26.22-R13.4-membres',"retour à la liste des membres")
        elif K=='contenu|désigner|': H(pgname,i,'13:R13.4-designer-responsable',"fenêtre « Désigner le responsable du dispositif », partie 13")
        elif K=='contenu|équipes des dossiers|': P(pgname,i,'F26.22-R13.4-equipes-des-dossiers',"onglet « Équipes des dossiers » : la page de la partie qui le montre")
        elif K=='contenu|composer l’équipe|':
            if pgname=='F26.22-R13.1-accueil-proprietaire': P(pgname,i,'F26.22-N13.2-equipe-du-dossier',"composer l'équipe de Maison Ferrand (0702) : la fenêtre « Équipe du dossier » dessinée pour ce dossier")
            else: P(pgname,i,'F26.22-N13.2-equipe-du-dossier',"composer l'équipe du dossier 0731 : fenêtre « Équipe du dossier » dessinée pour 0702 (au plus proche)",True)
        elif K=='contenu|voir la fiche|': P(pgname,i,'F26.22-N13.1-fiche-d-un-membre',"fiche de Sarah V. : seule fiche de membre dessinée (Paul R.), au plus proche",True)
        elif K=='contenu|échéancier|': H(pgname,i,'03:E3.13-echeancier-sans-jour-de-depot',"échéances à venir : échéancier du cabinet de Claire D., partie 03 (même cible que le menu)")
        elif K=='contenu|noter la date|': A(pgname,i,'Noter la date de fin de la relation avec un client',"aucune page ne montre la fenêtre ou le résultat de « Noter la date »")
        elif K=='contenu|ouvrir l’administration de la société|' or K=='contenu|l’administration de la société, page « comptes »|':
            A(pgname,i,'Administration de la société du cabinet (page « Comptes »)',"l'administration de la société du cabinet n'est dessinée pour aucun compte de cabinet")
        elif K=='contenu|saisir l’écriture de paie|': P(pgname,i,'F18.19-saisie-ecriture-de-paie',"fenêtre « Saisir l'écriture de paie » de la partie")
        elif K=='contenu|demander les variables à j. morel|': H(pgname,i,'18:N18.4-cabinet-demander-les-variables-du-mois',"fenêtre « Demander les variables du mois », partie 18")
        elif K=='contenu|ouvrir l’échange « paie »|': H(pgname,i,'15:R15.1-echanges-gestionnaire-de-paie',"échange « Paie » du dossier 0427 vu par la gestionnaire de paie, partie 15")
        elif K=='contenu|annuler|': P(pgname,i,'F18.19-R18.2-paie-et-dsn-dsn-a-deposer',"annuler la saisie : retour à Paie et DSN du dossier 0427",True)
        elif K=='contenu|tout voir|':
            if ini(pgname)=='PR': P(pgname,i,'F26.22-R17.5-echeancier-chef-de-mission',"« Tout voir » les échéances : échéancier de Paul R.")
            else: P(pgname,i,'F26.22-R17.5-echeancier-chef-de-mission',"« Tout voir » les échéances : seul échéancier d'un chef de mission dessiné (Paul R.), autre compte du cabinet")
        elif K=='contenu|voir tous les contrôles|':
            if ini(pgname)=='PR': H(pgname,i,'17:R17.2-controles',"« Voir tous les contrôles » du dossier 0427 pour le chef de mission, partie 17")
            else: H(pgname,i,'17:R17.2-controles-collaboratrice-comptable',"« Voir tous les contrôles » du dossier pour la collaboratrice comptable, partie 17")
        elif K=='contenu|page suivante|': AFF(pgname,i,"pagination du journal : change la tranche affichée, sans quitter l'écran")
        elif K=='contenu|préparer le téléchargement|': H(pgname,i,'14:R14.4-telechargement-pret-et-expire',"« Vos téléchargements » : téléchargement prêt, partie 14")
        elif K=='contenu|exporter|': H(pgname,i,'14:R14.1-export',"fenêtre « Exporter » de Ventes et achats, partie 14")
        elif K in('contenu|vingt jours précédents|','contenu|vingt jours suivants|'): P(pgname,i,'F26.22-R17.5-echeancier-chef-de-mission',"autre fenêtre de vingt jours de l'échéancier : seule fenêtre dessinée (au plus proche)",True)
        elif K=='contenu|classer|': H(pgname,i,'16:F16.12-affecter-mettre-en-attente',"« Classer » une opération bancaire : Affecter · mettre en attente, partie 16")
        elif K=='contenu|contre-passer l’affectation|': H(pgname,i,'16:F16.12-affecter-mettre-en-attente',"contre-passation d'une affectation : fenêtre « Affecter · mettre en attente », partie 16")
        elif K=='contenu|arrêter l’état au /|': H(pgname,i,'16:N16.4-releves-et-continuite',"arrêter l'état du rapprochement : relevés, continuité et états arrêtés, partie 16")
        elif K=='contenu|voir l’état du stock à une date|': H(pgname,i,'14:N14.2-etat-du-stock-cabinet',"fenêtre « État du stock à une date » vue par Inès B., partie 14")
        elif K=='contenu|valider les propositions prêtes|': H(pgname,i,'16:R16.5-ecritures-validees-et-extourne',"propositions validées : écritures validées, partie 16")
        elif K=='contenu|indiquer le crédit de tva|': H(pgname,i,'17:R17.1-tva-a-preparer',"fenêtre « Indiquer le crédit de TVA » de la TVA à préparer, partie 17")
        elif K=='contenu|recalculer|': P(pgname,i,'F14.11a-R17.1-tva-preparee',"recalcul de la TVA préparée : même écran")
        elif K=='contenu|valider et envoyer au client|': H(pgname,i,'17:R17.1-tva-envoyee-pour-accord',"TVA envoyée au client pour accord, partie 17")
        elif K=='contenu|enregistrer|': add(pgname,i,'sans_effet',"écran en lecture seule (« vous ne la changez pas ») : l'enregistrement n'a pas d'effet pour ce compte")
        elif K=='contenu|enregistrer au brouillard|': H(pgname,i,'16:R16.5-ecritures-brouillards',"écriture enregistrée au brouillard : écritures du dossier, partie 16")
        elif K=='contenu|figer novembre|': H(pgname,i,'16:N16.2-saisie-ecriture-mois-fige',"mois de novembre figé : saisie d'écriture · mois figé, partie 16")
        elif K=='contenu|nouvelle écriture|': H(pgname,i,'16:N16.2-saisie-ecriture-prete',"fenêtre « Saisir une écriture », partie 16")
        elif pgname=='F14.11a-R23.2-banque-versement-du-prestataire-affecte' and lab in TABS:
            if lab=='banque': P(pgname,i,pgname,"onglet Banque : la page elle-même") 
            else: h_tab(pgname,i,lab)
        elif K=='fenetre|fermer|':
            if pgname=='F26.22-N13.2-equipe-du-dossier': P(pgname,i,'F26.22-R13.4-equipes-des-dossiers',"fermer la fenêtre : la liste des équipes des dossiers qui est dessous",True)
            elif pgname.startswith('F26.22-N18.1'): P(pgname,i,'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',"fermer : Paie et DSN du dossier, non dessiné sans fenêtre pour 0655 ; au plus proche, celui de 0427 vu par Sarah V.",True)
            else: P(pgname,i,'F18.19-R18.2-paie-et-dsn-dsn-a-deposer',"fermer la fenêtre : Paie et DSN du dossier 0427 qui est dessous")
        elif K=='fenetre|annuler|':
            if pgname=='F26.22-N13.2-equipe-du-dossier': P(pgname,i,'F26.22-R13.4-equipes-des-dossiers',"annuler : la liste des équipes des dossiers qui est dessous",True)
            else: P(pgname,i,'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',"annuler : Paie et DSN du dossier, au plus proche (celui de 0427 vu par Sarah V.)",True)
        elif K=='fenetre|me désigner signataire|': AFF(pgname,i,"remplit le choix du signataire de la fenêtre avec le membre connecté, sans quitter l'écran")
        elif K=='fenetre|reprendre l’équipe de atelier morel|': AFF(pgname,i,"recopie l'équipe de Atelier Morel dans les champs de la fenêtre, sans quitter l'écran")
        elif K=='fenetre|enregistrer l’équipe|': P(pgname,i,'F26.22-R13.4-equipes-des-dossiers',"équipe enregistrée : la liste des équipes des dossiers (Maison Ferrand n'y est plus sans signataire, au plus proche)",True)
        elif K=='fenetre|déposer en remplaçant le précédent|': P(pgname,i,'F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',"dépôt des pièces de paie validé : Paie et DSN du dossier, au plus proche (celui de 0427 vu par Sarah V.)",True)
        elif K=='fenetre|retirer du cabinet|': H(pgname,i,'13:N13.1-fiche-membre-retire',"membre retiré : fiche d'un membre retiré, partie 13")
        else:
            print('NON TRAITE',pgname,i,K)

add('F26.22-N18.1-cabinet-le-depot-remplace-le-precedent',43,'hors',"onglet Échanges du dossier 0655 : la règle mécanique menait à la page du dossier 0731 (autre dossier) ; échanges du dossier, partie 15",cible_hors='15:R15.1-echanges-du-dossier')
add('F26.22-R15.1-echanges-lien-termine',39,'hors',"onglet Paie et DSN du dossier 0731 : la règle mécanique menait à la page du dossier 0655 (autre dossier) ; onglet Paie d'un dossier au lien terminé, partie 18",cible_hors='18:R18.1-onglets-lien-termine')
json.dump(ELEM,open('elements.json','w'),ensure_ascii=False,indent=1)
print(len(ELEM),'éléments décidés')

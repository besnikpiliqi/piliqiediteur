# Menus exacts de vague-c.md et phrases « » données, sur les pages du lot.
import re, html
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def texte(x): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<svg.*?</svg>','',x,flags=re.S))).split())
def menu(p):
    s=open(EC+p,encoding='utf8').read(); n=re.search(r'<nav\b[^>]*id="side".*?</nav>',s,re.S)[0]
    out=[]
    for t in re.findall(r'<button\b.*?</button>|<div class="ng">.*?</div>',n,re.S):
        if 'fi-ten' in t: continue
        if 'ni--version' in t: out.append('PIED'); continue
        if t.startswith('<div'): out.append('['+texte(t)+']'); continue
        x=re.sub(r'<small.*?</small>','',t,flags=re.S); nd=re.search(r'class="nd">(\d+)<',x)
        out.append(nd[1] if nd else texte(x))
    return out
def l(x): return [a.strip() for a in x.split('·')]
D=l('0427·0512·0388·0633·0641·0655·0702·0731')
FIN=['[Finances]']+l('Banque·Trésorerie·Impôts et taxes·Rémunérations·Associés et dividendes')+['[Comptabilité]']+l('Tenue de l’exercice·Écritures·Grand livre·Balance·Lettrage·Immobilisations·Contrôles·Clôture de l’exercice·Fichier des écritures')
CAB=l('Membres et équipes·Identité du cabinet·Méthodes du cabinet·Vérification·Télécharger les documents·Honoraires à facturer·Mon temps·Journal des dossiers·Journal d’audit·Données personnelles·Abonnement·Assistance de PILIQI')
tete=l('Accueil·Dossiers·Invitations et demandes·Portefeuille·Juridique·Échéancier·Messagerie')
soc=l('Tableau de bord·Mon expert-comptable·Échanges·Comptes·Vérification·Identité·Établissements·Paramètres fiscaux·Les caisses·Ventes·Recettes·Achats et dépenses·Fournisseurs·Stock et occasions·Charges·TVA·Facture électronique·Télécharger les documents·Journal d’audit')+FIN+l('Données personnelles·Intégrations·Abonnement·Assistance de PILIQI')+['PIED']
M='images-module-1d/'
att={
 M+'REF-1-menu-proprietaire-espace-de-la-societe.html':soc,
 M+'REF-5-menu-expert-comptable-declare.html':l('Accueil·Membres et équipes·Échéancier·Messagerie·Télécharger les documents')+['[Mon dossier]','SARL Troc Multimédia','PIED'],
 M+'REF-11-menu-proprietaire-espace-du-cabinet.html':tete+['[Dossiers]']+D+['[Cabinet]']+CAB+['PIED'],
 M+'REF-12-menu-membre-chef-de-mission-espace-du-cabinet.html':[x for x in tete if x!='Invitations et demandes']+['[Mes dossiers]']+D+['[Cabinet]']+[x for x in CAB if x not in ('Méthodes du cabinet','Journal d’audit','Données personnelles','Abonnement','Assistance de PILIQI')]+['PIED'],
 M+'REF-13-menu-proprietaire-panneau-du-cabinet.html':l('Tableau de bord·La société')+['[Ventes]']+l('Clients·Factures·Avoirs·Paiements·Clôtures·E-reporting·Registre sécurisé·Télécharger les documents')+['[Catalogue]','Services','[Achats]','Factures d’achat','[Paramètres]']+l('Coordonnées·Équipe de l’établissement·Réglages des factures·Relances·Données personnelles·Paiement en ligne'),
 M+'REF-14-menu-proprietaire-administration-du-cabinet.html':l('Tableau de bord·Comptes·Établissements·Paramètres fiscaux·Ventes·Recettes·Charges·TVA·Facture électronique·Télécharger les documents')+FIN+['Intégrations','PIED'],
}
ko=0
for p,a in att.items():
    m=menu(p)
    if m!=a: ko+=1; print('MENU',p,'\n  attendu',a,'\n  lu     ',m)
# REF-3 : sous-suite de REF-1
m=menu(M+'REF-3-menu-administratrice-de-tous-les-etablissements.html'); it=iter(soc)
if not all(x in it for x in m): ko+=1; print('REF-3 hors ordre',m)
print('REF-3 sans :',[x for x in soc if x not in m])
# phrases données
for row in open(W+'ecrans-vagues/vague-c-table.tsv',encoding='utf8'):
    c=row.rstrip('\n').split('\t')
    if c[1]!='WCa' or c[2]!='corriger': continue
    for ph in re.findall(r'Phrase(?: de la page)?\s*:\s*« (.*?[.!?]) »|même phrase',c[5]):
        if not ph: continue
        s=texte(open(EC+c[0],encoding='utf8').read())
        ok=ph in s
        if not ok: ko+=1
        print('PHRASE', 'ok' if ok else 'ABSENTE', c[0].split('/')[-1][:40], ph[:70])
for p in ('images-module-13-E13.2-cabinet-comptable-expert-comptable-declare.html',):
    s=texte(open(EC+M+p,encoding='utf8').read())
    for ph in ('La double authentification est obligatoire pour chaque personne, dès sa première connexion. Chaque geste ci-dessus demande votre code de double authentification.','Il travaille dans l’espace comptable, jamais dans l’espace de la société.'):
        print('PHRASE','ok' if ph in s else 'ABSENTE','declare',ph[:60])
    print('QNV après les noms :',s.count('· Qualité non vérifiée par PILIQI.')+len(re.findall(r'(?:Léa M\.|Hugo T\.) Qualité non vérifiée par PILIQI\.',s)),'/ 3')
# accueil : À faire
s=open(EC+M+'images-module-26b-F26.22-R13.1-accueil-proprietaire.html',encoding='utf8').read()
a=s.index('>Tout<span class="filtre__nombre">'); li=[x for x in re.findall(r'<li>(?:(?!</li>).)*</li>',s[a:],re.S) if 'liste13__' in x]
print('lignes À faire :',len(li))
import collections
ct=collections.Counter()
for x in li:
    c=re.search(r'class="dnum[^"]*"[^>]*>(\d{4})<|>(0\d{3})<',x)
    ct[(c[1] or c[2]) if c else 'sans']+=1
print(sorted(ct.items()), sum(ct.values()))
print('ko',ko)

"""Cinq écrans : les membres du comptable déclaré par la société (EQC79 à EQC84). Sortie : essai/."""
import re,os
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'; OUT='/tmp/claude-0/s/776445562285/scratchpad/integration-29/essai/'
L=lambda f:open(EC+f,encoding='utf-8').read()
def un(s,a,b,n=1):
    assert s.count(a)==n,(a[:70],s.count(a)); return s.replace(a,b)
MB=L('images-module-13/R13.4-membres.html'); NM=L('images-module-13/R13.4-nouveau-membre.html'); FO=L('images-module-24/N24.10-changer-vos-fonctions-charges-ajoutee.html'); AF=L('images-module-24/N24.14-a-faire-cabinet-attend-votre-lien.html')
BC=L('images-module-1d/images-module-14-N14.3-bonjour-expert-comptable.html'); SO=L('images-module-1d/images-module-13-E13.2-cabinet-comptable-expert-comptable-declare.html')
def coquille(s,src,actif):
    h=src[src.index('<header class="top"'):src.index('<main')]
    h=h.replace('class="ni on"','class="ni"').replace(' aria-current="page"','')
    m=[x for x in re.finditer(r'<button class="ni"[^>]*>(?:(?!</button>).)*</button>',h,re.S) if f'>{actif}<' in x.group(0)]; assert len(m)==1,(actif,len(m))
    h=h[:m[0].start()]+m[0].group(0).replace('class="ni"','class="ni on" aria-current="page"',1)+h[m[0].end():]
    return s[:s.index('<header class="top"')]+h+s[s.index('<main'):]
def titre(s,t,d):
    s=re.sub(r'<title>.*?</title>',f'<title>{t}</title>',s,count=1,flags=re.S)
    return re.sub(r'(<meta[^>]*name="description"[^>]*content=")[^"]*|(<meta[^>]*content=")[^"]*(?="[^>]*name="description")',lambda m:(m.group(1) or m.group(2))+d,s,count=1)
# --- Membres et équipes, vu par le comptable déclaré
ok='<span class="pastille pastille--ok"><span class="pastille__point"></span>%s</span>'
def ligne(i,av,nom,sous,co,role,cl,da=True):
    d=ok%'En service' if da else '<span class="pastille pastille--attention"><span class="pastille__point"></span>À mettre en service</span>'
    return (f'<div class="tab13__ligne" role="row"><div data-l="Nom" role="cell"><span class="tab13__nom"><span class="avatar avatar--moyen {av}">{i}</span><span><b>{nom}</b><small>{sous}</small></span></span></div>'
     f'<div data-l="Dernière connexion" role="cell">{co}</div><div data-l="Rôle" role="cell"><span class="roles13"><span class="role13 {cl}">{role}</span></span></div>'
     f'<div data-l="Double authentification" role="cell">{d}</div><div data-l="Statut" role="cell">{ok%"Actif"}</div><div data-l="" role="cell" class="tab13__droite"><a class="bouton bouton--secondaire" href="#">Fiche</a></div></div>')
JP=ligne('JP','avatar--proprietaire','Jean P.','Déclaré par la société','Aujourd’hui à 08:52','Tous les gestes du dossier','role13--sig')
LM=ligne('LM','avatar--administrateur','Léa M.','Identifiant <span class="nombre-fixe">52907418</span>','Aujourd’hui à 09:10','Collaboratrice comptable','role13--compta')
HT=ligne('HT','avatar--administrateur','Hugo T.','Identifiant <span class="nombre-fixe">60318275</span>','Hier à 17:34','Assistant','role13--assist')
info=MB[0:0]
def membres(bande,plein,nouveau='<a class="bouton bouton--principal" href="#">%sNouveau membre</a>'):
    s=coquille(MB,BC,'Membres et équipes'); i=s.index('<main'); j=s.index('</main>'); m=s[i:j]
    plus=re.search(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)Nouveau membre</a>',m,re.S)
    b=nouveau%plus.group(1) if not plein else f'<button class="bouton bouton--principal" disabled type="button" aria-describedby="limite">{plus.group(1)}Nouveau membre</button>'
    m=m.replace(plus.group(0),b)
    m=re.sub(r'<p class="entete-page__sous-titre">.*?</p>','<p class="entete-page__sous-titre">Cabinet Voisin · dossier de SARL Troc Multimédia</p>',m,count=1,flags=re.S)
    a=m.index('<div class="bloc-onglets13">'); o=m.index('<div class="barre-outils">'); m=m[:a]+bande+m[o:]
    for x,y in (('Tous<span class="filtre__nombre">7','Tous<span class="filtre__nombre">3'),('Actifs<span class="filtre__nombre">6','Actifs<span class="filtre__nombre">3'),('Retirés<span class="filtre__nombre">1','Retirés<span class="filtre__nombre">0')): m=un(m,x,y)
    t=m.index('<div class="tab13"'); 
    tab=('<div class="tab13" style="--cols:minmax(0,1.9fr) minmax(0,1.4fr) minmax(0,1.9fr) minmax(0,1.4fr) minmax(0,.8fr) auto" role="table"><div class="tab13__tete" role="row">'+''.join(f'<span role="columnheader">{x}</span>' for x in ('Nom','Dernière connexion','Rôle','Double authentification','Statut',''))+f'</div>{JP}{LM}{HT}</div><p class="petit13" style="margin-top:14px">Affichage de 1 à 3 sur 3 membres</p></div>')
    return s[:i]+m[:t]+tab+s[j:]
IC=re.search(r'<div class="alerte alerte--info"[^>]*>(<svg.*?</svg>)',NM,re.S).group(1)
def bande(t,p,bouton='',cl='info'):
    return f'<div class="alerte alerte--{cl}" id="limite" role="status" style="display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-bottom:18px">{IC}<div class="alerte__texte" style="flex:1 1 320px"><p><b>{t}</b></p><p>{p}</p></div>{bouton}</div>'
A=membres(bande('Votre client a ouvert 2 comptes pour les membres de votre cabinet, tous utilisés.','Demandez-lui d’en ajouter.','<a class="bouton bouton--secondaire" href="#">Demander un compte</a>'),True)
A=titre(A,'Membres et équipes du comptable déclaré','Le comptable déclaré par la société, ses deux membres, et le nombre de comptes ouverts par son client, atteint.')
B=membres(bande('Votre demande est envoyée à SARL Troc Multimédia.','Envoyée le 03/12/2027 à 10:12. Dès que votre client ajoute un compte, vous créez votre membre ici.','<span class="pastille pastille--attention"><span class="pastille__point"></span>En attente</span>'),True)
B=titre(B,'Membres et équipes du comptable déclaré : demande envoyée','La demande d’un compte attend la réponse de la société ; une seule attend à la fois.')
# --- Nouveau membre
C=membres(bande('Votre client a ouvert 3 comptes pour les membres de votre cabinet, 2 utilisés.','Vous pouvez encore créer 1 membre.'),False)
w=NM[NM.index('<div class="voile'):]; w=re.sub(r'<p class="fenetre__sous-titre">.*?</p>','<p class="fenetre__sous-titre">Cabinet Voisin · dossier de SARL Troc Multimédia</p>',w,count=1,flags=re.S)
w=un(w,'value="Élise Fournier"','value="Nora B."'); w=un(w,'(propriétaire)</label>','</label>')
roles=('Chef de mission','Collaborateur comptable','Assistant','Consultation')
r=('<div class="champ"><label class="champ__libelle" for="nm-role">Rôle dans le dossier</label><select class="champ__saisie" id="nm-role">'+''.join(f'<option{" selected" if x==roles[1] else ""}>{x}</option>' for x in roles)+'</select></div>'
   '<fieldset style="border:0;margin:0;padding:0"><legend class="champ__libelle" style="margin-bottom:8px">Et aussi, si besoin</legend><div style="display:flex;flex-wrap:wrap;gap:10px 28px"><label style="display:grid;grid-template-columns:18px auto;gap:8px;align-items:center;font-size:14px"><input type="checkbox" style="width:16px;height:16px;min-width:0;margin:0"><span>Gestionnaire de paie</span></label><label style="display:grid;grid-template-columns:18px auto;gap:8px;align-items:center;font-size:14px"><input type="checkbox" style="width:16px;height:16px;min-width:0;margin:0"><span>Juriste</span></label></div></fieldset>')
w=un(w,'<div class="grille-champs">','<div class="grille-champs" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">'); k=w.index('<div class="alerte alerte--info"'); w=w[:k]+r+w[k:]
x=C.index('</main>')+7; fin=C[x:]; C=C[:x]+w; assert fin.count('</div>')>=1
C=titre(C,'Nouveau membre du comptable déclaré','Le comptable déclaré crée un membre et lui donne son rôle dans le dossier.')
# le style des champs vient de la page de la fenêtre
st=re.findall(r'<style.*?</style>',NM,re.S); C=re.sub(r'<style.*?</style>','',C,flags=re.S).replace('</head>',''.join(st)+'</head>',1)
# --- « À faire » de la société
D=coquille(AF,SO,'Tableau de bord'); i=D.index('<main'); m=D[i:]
for a,b in (('<h1>BOULANGERIE DES QUAIS</h1>','<h1>TROC MULTIMÉDIA</h1>'),('title="E. Collin · Propriétaire · SARL Boulangerie des Quais">EC<','title="J. Masson · Propriétaire · SARL Troc Multimédia">JM<'),('Bonjour E. Collin','Bonjour J. Masson'),('Propriétaire de BOULANGERIE DES QUAIS','Propriétaire de TROC MULTIMÉDIA'),
  ('<b>Abonnement</b> · Cabinet Exemple attend votre lien : le lien avec un cabinet est dans « Votre comptable ».','<b>Mon expert-comptable</b> · Cabinet Voisin demande un compte pour un membre de son équipe.'),
  ('Ajoutez « Votre comptable » : l’invitation de Cabinet Exemple devient votre lien ; vous pouvez aussi la refuser.','Vous avez ouvert 2 comptes, tous utilisés. Un membre de plus : 5,00 € HT par mois, du jour où il est créé.'),
  ('href="#">Changer vos fonctions et vos options</a>','href="#">Ajouter un compte</a>'),('href="#">Refuser l’invitation</a>','href="#">Refuser</a>')): m=un(m,a,b)
D=titre(D[:i]+m,'« À faire » : le comptable demande un compte','La demande du comptable déclaré, à accepter ou à refuser par le propriétaire.')
# --- la fenêtre des options
E=coquille(FO,SO,'Abonnement') if '>Abonnement<' in SO[SO.index('<nav'):SO.index('</nav>')] else None
if E is None:
    n=SO[SO.index('<nav'):SO.index('</nav>')]; j=re.search(r'<button class="ni"[^>]*>(?:(?!</button>).)*>Journal d’audit<.*?</button>',n,re.S)
    f=re.search(r'<button class="ni[^"]*"[^>]*>(?:(?!</button>).)*>Abonnement<.*?</button>',FO,re.S).group(0).replace('class="ni on"','class="ni"').replace(' aria-current="page"','')
    E=coquille(FO,SO.replace(j.group(0),j.group(0)+f,1),'Abonnement')
i=E.index('<main'); m=E[i:].replace('SARL Boulangerie des Quais','SARL Troc Multimédia').replace('Forfait et 3 fonctions','Forfait et 5 fonctions')
m=un(m,'<small>Cochée à l’instant : 8,00 € de plus par mois.</small>',''); m=un(m,'<small>Ajoutée avec « TVA en temps réel » : 8,00 € de plus par mois.</small>','')
def coche(m,nom,oui):
    q=re.search(r'<label class="p24-radio(?: p24-radio--on)?"><input type="checkbox"[^>]*/> <span><b>'+nom+' · .*?</label>',m,re.S); o=q.group(0)
    n=re.sub(r'^<label class="[^"]*"><input type="checkbox"[^>]*/>','<label class="p24-radio'+(' p24-radio--on' if oui else '')+'"><input type="checkbox"'+(' checked=""' if oui else '')+'/>',o)
    if oui: n=re.sub(r'<br/?>\s*[\d,]+ € de plus par mois\.','',n)
    elif 'de plus par mois' not in n: n=n.replace('</small></span>','<br>5,00 € de plus par mois.</small></span>')
    return m.replace(o,n)
for n,o in (('Chiffres clés',0),('Trésorerie',0),('Comptabilité',1),('Votre comptable',1)): m=coche(m,n,o)
m=un(m,'<b>Plafond de 79 € HT par mois.</b>','<b>Forfait et fonctions : 67,00 € HT. Plafond de 79 € HT par mois.</b>')
m=un(m,'2, dont 1 compris : ils suivent vos établissements ouverts','1, compris : il suit vos établissements ouverts')
B1='style="width:42px;height:42px;border:1px solid var(--line,#d1d5db);border-radius:10px;background:var(--card,#fff);color:inherit;font-size:20px;line-height:1;cursor:pointer" type="button"'
m=un(m,'<div class="champ__valeur">aucun en plus du vôtre, 1 compris</div></div>','<div class="champ__valeur" style="height:auto;padding-block:9px;line-height:1.45">5 en plus du vôtre, dont 1 compris : 3 comptes de votre société et 2 membres de votre cabinet comptable</div></div>'
 f'<div class="champ" role="group" aria-labelledby="mb-t"><span class="champ__libelle" id="mb-t">Membres de votre cabinet comptable</span><div style="display:flex;align-items:center;gap:14px"><button aria-label="Un compte de moins" {B1}>−</button><output style="min-width:24px;text-align:center;font-size:18px;font-weight:600">3</output><button aria-label="Un compte de plus" {B1}>+</button></div>'
 '<p class="champ__aide">Cabinet Voisin crée lui-même ses membres, dans ce nombre. Chaque membre créé compte comme un compte : 5,00 € HT par mois. Votre comptable, Jean P., ne compte pas.</p></div>')
k=m.index('<div class="confirmation">'); m=m[:k]+f'<div class="alerte alerte--info" role="status">{IC}<div class="alerte__texte"><p><b>Aujourd’hui : 87,00 € HT par mois</b>, soit 67,00 € + 4 comptes en plus à 5,00 €. TVA 17,40 €, total 104,40 € TTC.</p><p>Quand le troisième membre est créé : 92,00 € HT, soit 110,40 € TTC.</p></div></div>'+m[k:]
E=titre(E[:i]+m,'Changer vos fonctions et vos options : les membres du comptable','Le propriétaire fixe le nombre de comptes ouverts aux membres de son comptable déclaré.')
os.makedirs(OUT,exist_ok=True)
for n,s in (('images-module-13-R13.4-membres-du-comptable-declare',A),('images-module-13-R13.4-demande-d-un-compte-envoyee',B),('images-module-13-R13.4-nouveau-membre-du-comptable-declare',C),('images-module-24-N24.14-a-faire-demande-d-un-compte',D),('images-module-24-N24.10-changer-vos-fonctions-membres-du-comptable',E)):
    assert 'Exemple' not in re.sub(r'<style.*?</style>|<[^>]+>','',s[s.index('<body'):],flags=re.S),n
    open(OUT+n+'.html','w',encoding='utf-8').write(s); print(n,len(s)//1024)

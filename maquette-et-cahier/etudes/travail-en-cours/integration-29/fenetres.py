"""Les fenêtres à montrer, chacune sur sa page de fond. Sortie dans integration-29/essai, hors de la maquette jusqu'à l'accord."""
import re
R='/tmp/claude-0/s/776445562285/scratchpad/'; EC=R+'maquette/maquette-et-cahier/en-cours/'; O=R+'integration-29/essai/'; D1='images-module-1d/'
L=lambda p:open(EC+p+'.html',encoding='utf-8').read()
def regles(css):
    """Règles d'une feuille, media comprises, découpées par accolades."""
    o=[];i=0;n=len(css)
    while i<n:
        a=css.find('{',i)
        if a<0: break
        p=1;j=a+1
        while p and j<n: p+=(css[j]=='{')-(css[j]=='}'); j+=1
        o.append((css[i:a].strip(),css[i:j])); i=j
    return o
def style(src,base,bloc):
    cl=set(c for x in re.findall(r'class="([^"]*)"',bloc) for c in x.split()); css='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',src,re.S)); cb='\n'.join(re.findall(r'<style[^>]*>(.*?)</style>',base,re.S))
    man={c for c in cl if '.'+c not in cb and '.'+c in css}
    if not man: return ''
    o=[t for s,t in regles(css) if 'font-face' not in s and any(re.search(r'\.'+re.escape(c)+r'(?![\w-])',t) for c in man) and len(t)<4000]
    print('   classes ajoutées',sorted(man),len(o)); return '<style>'+'\n'.join(o)+'</style>'
def voile(s): i=s.find('<div class="voile'); j=s.index('</section></div>',i)+len('</section></div>'); return s[i:j].replace(' voile--grande"','" style="align-items:flex-start"').replace('2035-2027-0388.pdf','2035-2027.pdf').replace('name="motif" rows="3"','name="motif" rows="3" style="height:auto;min-height:88px;padding-block:10px"')
def ecrit(nom,base,titre,bloc='',src=None,verif=()):
    s=base; i=s.find('<div class="voile')
    if i>0: s=s[:i]+s[s.index('</section></div>',i)+len('</section></div>'):]
    if bloc:
        k=s.rindex('</main></div>')+len('</main></div>'); s=s[:k]+bloc+s[k:]
        if src: s=s.replace('</head>',style(src,base,bloc)+'</head>',1)
    s=re.sub(r'<aside class="annotation".*?</aside>','',s,flags=re.S)
    s=re.sub(r'<title>.*?</title>','<title>%s</title>'%titre,s,count=1,flags=re.S)
    for v in verif: assert v in s,(nom,v)
    open(O+nom+'.html','w',encoding='utf-8').write(s); print(nom,len(s))
def un(t,*ab):
    for a,b in ab: assert t.count(a)>=1,a; t=t.replace(a,b)
    return t
N=D1+'images-module-11-N11.'
# modèles et règles de la société
src=L('images-module-16/N16.7-fenetre-modele-d-ecriture-vide'); ecrit('images-module-11-N11.23-fenetre-nouveau-modele',L(N+'23-modeles-d-ecritures'),'Modèles d’écritures · nouveau modèle',un(voile(src),('· Cabinet Exemple','· SAS Mobile Express'),('Compte du plan standard','Compte de la société')),src)
src=L('images-module-16/N16.7-fenetre-regle-d-affectation-vide'); ecrit('images-module-11-N11.24-fenetre-nouvelle-regle',L(N+'24-regles-de-banque'),'Règles d’affectation · nouvelle règle',un(voile(src),('· Cabinet Exemple','· SAS Mobile Express'),('Un compte du plan standard du cabinet : charge, produit ou trésorerie, jamais un compte de tiers.','Un compte de la société, comme 627 (frais de banque) ou 431 (Urssaf) ; jamais celui d’un client, d’un fournisseur ou de la TVA.')),src)
# 2035
src=L('images-module-17/R17.3-declaration-2035-noter-le-depot'); ecrit('images-module-11-N11.21-fenetre-noter-le-depot',L(N+'21-declaration-2035-preparee'),'Déclaration 2035 · noter le dépôt',un(voile(src),('Dr A. K. · déclaration 2035','EI Studio Marchal · déclaration 2035')),src)
# pièces
P=L(N+'22-pieces-de-la-comptabilite'); PC=('Lambert Avocats · FA-2027-088 · 1\u202f200,00\u00a0€','Clim Services · CS-2027-448 · 360,00\u00a0€')
def piece(t): return re.sub(r'Lambert Avocats · FA-2027-088 · 1\s200,00\s€',PC[1],t)
src=L('images-module-16/N16.3-choix-ecriture-laquelle-joindre-piece-cote-cabin'); b=piece(voile(src)); b=un(b,('Honoraires juridiques : contrat de dépôt-vente','Entretien de la climatisation'),('FA-2027-088','CS-2027-448')); b=re.sub(r'1\s200,00\s€','360,00\u00a0€',b); ecrit('images-module-11-N11.22-fenetre-joindre-a-une-ecriture',P,'Pièces · joindre à une écriture',b,src)
src=L('images-module-16/N16.3-choix-operation-bancaire-laquelle-joindre-piece'); b=piece(voile(src)); b=re.sub(r'1\s200,00\s€','360,00\u00a0€',b); b=un(b,('PRLV SEPA LAMBERT AVOCATS','PRLV SEPA CLIM SERVICES'),('Compte courant · •••• 7305','Banque · 6411'),('CB FOURNITURES BUREAU NANTES','CB FOURNITURES BUREAU PARIS'),('des comptes que vous voyez','de vos comptes'),('<table class="apercu__table">','<table class="apercu__table" style="min-width:0">')); ecrit('images-module-11-N11.22-fenetre-joindre-a-une-operation',P,'Pièces · joindre à une opération',b,src)
src=L('images-module-16/N16.3-piece-classee-sans-ecriture-motif-demande-cote-c'); b=piece(voile(src)); ecrit('images-module-11-N11.22-fenetre-classer-sans-ecriture',P,'Pièces · classer sans écriture',b,src)
# travaux d'inventaire : l'impôt
t=L('images-module-11/N11.9-tout-valide'); i=t.index('Impôt sur les sociétés de 2027'); q=t[i:]; q=q.replace('pastille--ok','pastille--attention',1).replace('Validé','À faire',1); t=t[:i]+q
src=L('images-module-11/N11.9-valider-les-dotations'); b=voile(src); c=b.index('<tbody>')+7; d=b.index('<tr class="ligne-total">'); gr='<span class="gris">–</span>'
b=b[:c]+f'<tr><td class="nombre-fixe">695</td><td>Impôts sur les bénéfices</td><td class="num"><input class="champ__saisie champ__saisie--petit" value="40\u202f025,00" autocomplete="off" aria-label="Débit du compte 695"></td><td class="num">{gr}</td></tr><tr><td class="nombre-fixe">444</td><td>État · impôts sur les bénéfices</td><td class="num">{gr}</td><td class="num"><span class="nombre-fixe">40\u202f025,00</span></td></tr>'+b[d:]
b=re.sub(r'11\s162,42','40\u202f025,00',b); b=b.replace('<table class="apercu__table">','<table class="apercu__table" style="min-width:0">'); b=un(b,('Dotations aux amortissements de 2027','Impôt sur les sociétés de 2027'),('Tableau des immobilisations de 2027','Votre estimation de l’impôt de 2027')); b=re.sub(r'<p class="phrase-grise">.*?</p>','<p class="phrase-grise">Le montant vient de votre dernière estimation, dans « Impôts et taxes » : corrigez-le si besoin. Ce travail se valide en dernier, après tous les autres.</p>',b,flags=re.S)
ecrit('images-module-11-N11.9-fenetre-valider-l-impot',t,'Travaux d’inventaire · valider l’impôt',b,src)
# clôture qui attend
s=L('images-module-11/N11.10-cloturer-l-exercice'); a='<div class="fi-stack"><div class="pile-m5">'; assert s.count(a)==1
ico='<svg class="i" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3 2"/></svg>'
s=s.replace(a,a+f'<div class="alerte alerte--info" role="status">{ico}<div class="alerte__texte"><p>La clôture attend que votre comptable ait terminé.</p></div></div>'); i=s.index('Clôture : FEC et à-nouveaux'); q=s[i:]; q=q.replace('pastille--attention','pastille--neutre',1).replace('À faire','En attente',1); q=re.sub(r'<a class="bouton bouton--principal" href="#">((?:<svg.*?</svg>)?Clôturer l’exercice)</a>',r'<button class="bouton bouton--principal" type="button" disabled style="opacity:.5;cursor:not-allowed">\1</button>',q,count=1,flags=re.S); s=s[:i]+q
ecrit('images-module-11-N11.10-cloture-attend-le-comptable',s,'Clôture de l’exercice · votre comptable n’a pas terminé',verif=('disabled style',))
# dernière facture
h=L(D1+'images-module-17-N17.5-honoraires-a-facturer-liste').replace('data-l="Montant HT"','data-l="Montant TTC"'); a='</section></div></main>'; assert h.count(a)==1
lig=lambda p,n,m,e,c:f'<div class="tab13__ligne" role="row"><div data-l="Période" role="cell">{p}</div><div data-l="Nature" role="cell">{n}</div><div data-l="Montant TTC" role="cell"><span class="monnaie14">{m}</span></div></div>'
carte='''<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Dernière facture · 1 dossier au lien terminé</h2></div><p class="phrase-grise">Après la fin du lien, une seule dernière facture se fait, pour le travail d’avant la fin.</p><div class="tab13 tab14" style="--cols:minmax(0,1.5fr) minmax(0,1fr) minmax(0,2fr) 110px 110px 210px" role="table"><div class="tab13__tete" role="row"><span role="columnheader">Dossier</span><span role="columnheader">Fin du lien</span><span role="columnheader">À reprendre</span><span role="columnheader" class="r">Montant TTC</span><span role="columnheader">État</span><span role="columnheader"></span></div><div class="tab13__ligne" role="row"><div data-l="Dossier" role="cell"><span class="code13">0731</span> Café Rivoli</div><div data-l="Fin du lien" role="cell">30/11/2027</div><div data-l="À reprendre" role="cell">2 lignes · provision de 240,00\u00a0€ à déduire</div><div data-l="Montant TTC" role="cell"><span class="monnaie14">684,00\u00a0€</span></div><div data-l="État" role="cell"><span class="pastille pastille--attention"><span class="pastille__point"></span>À faire</span></div><div data-l="" role="cell" class="tab13__droite"><a class="bouton bouton--principal" href="#">Faire la dernière facture</a></div></div></div></section>'''
h=h.replace(a,'</section>'+carte+'</div></main>'); src=L(D1+'images-module-17-N17.5-honoraires-emettre-une-facture'); b=voile(src); c=b.index('<div class="fenetre__corps"'); d=b.index('<div class="fenetre__pied">')
lg=lambda i,t,x,m:f'<label for="df{i}" style="display:grid;grid-template-columns:18px minmax(0,1fr) auto;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--m1-trait,#e4e4e7);cursor:pointer"><input id="df{i}" type="checkbox" checked style="margin:0;width:16px;height:16px"><span>{t}<small style="display:block;color:var(--mu,#71717a)">{x}</small></span><b style="font-weight:600;white-space:nowrap">{m}\u00a0€</b></label>'
corps='<div class="fenetre__corps" style="display:grid;gap:14px"><p class="fenetre__texte">Le lien a pris fin le 30/11/2027. Choisissez ce que reprend la dernière facture.</p><div>'+lg(1,'Forfait mensuel','Novembre 2027 · à facturer','504,00')+lg(2,'Travail en plus · dossier de prêt','Octobre 2027 · mis de côté','180,00')+'</div><dl class="donnees13"><div><dt>Client</dt><dd>SARL Café Rivoli</dd></div><div><dt>Établissement</dt><dd>Cabinet Exemple · Lyon 2e</dd></div><div><dt>Montant HT</dt><dd>570,00\u00a0€</dd></div><div><dt>TVA 20\u00a0%</dt><dd>114,00\u00a0€</dd></div><div><dt>Montant TTC</dt><dd>684,00\u00a0€</dd></div><div><dt>Provision déjà payée</dt><dd>−\u00a0240,00\u00a0€</dd></div><div><dt>Reste à payer</dt><dd><b>444,00\u00a0€</b></dd></div></dl><div class="alerte alerte--info" role="status">'+ico+'<div class="alerte__texte"><p>C’est la seule facture possible après la fin du lien. Les lignes que vous ne cochez pas se ferment.</p></div></div></div>'
b=b[:c]+corps+b[d:]; b=un(b,('>Préciser et émettre</h2>','>Dernière facture</h2>'),('0641 Mobile Express · novembre 2027','0731 Café Rivoli · lien terminé')); b=re.sub(r'Préciser et émettre</a>','Émettre la dernière facture</a>',b)
ecrit('images-module-17-N17.5-derniere-facture-liste',h,'Honoraires à facturer · dernière facture'); ecrit('images-module-17-N17.5-fenetre-derniere-facture',h,'Dernière facture · dossier au lien terminé',b,src)

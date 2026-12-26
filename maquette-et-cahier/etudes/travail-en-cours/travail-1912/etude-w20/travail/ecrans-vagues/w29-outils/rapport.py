import json, re, collections
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/w29-releve'
men={d['f']:d for d in json.load(open('menus.json'))}
rows=json.load(open('rows.json'))
ch={l.split('\t')[0]:l.rstrip('\n').split('\t')[2] for l in open(OUT+'/releve-maquette.tsv',encoding='utf-8').read().split('\n')[1:] if l}
def montre(x):
    f=x['f']; d=men.get(f,{})
    t=open('texte/'+f+'.txt',encoding='utf-8').read() if f in men else ''
    m=[]
    if x['name']=='index':
        return "page d'index du module : légendes ou liens qui citent la case ou ses écrans"
    if x['control']: m.append("case dessinée")
    if x['stepper']: m.append("frise avec l'étape « Votre vente »")
    if x['recap']: m.append("récapitulatif « Votre vente »")
    if x['sc']:
        s="menu du panneau du propriétaire sans « Caisse »"
        if d.get('h1')=='Tableau de bord':
            miss=[v for v in ('Caisse','Nouvelle facture') if v not in d['btn']]
            if miss: s+=", accès rapides sans "+' ni '.join('« %s »'%v for v in miss)
        m.append(s)
    if x['name'].startswith('N26.1-'): m.append("tableau de bord du cabinet sans « Nouvelle facture »")
    if 'sauf celui de vendre' in t: m.append("texte « sauf celui de vendre »")
    if 'se décoche : vous la cochez' in t or 'Cochez « Je vends' in t: m.append("texte « se décoche » ou « Cochez »")
    if 'Vous ne vendez pas' in t: m.append("texte « Vous ne vendez pas »")
    if any(re.search(r'moi-?même|qui y vend lui-même|sans caisse personnelle',a) for a in d.get('aside',[])): m.append("bande qui cite la case ou la règle")
    return ', '.join(m) if m else "texte qui cite la case"
rows.append(dict(f='images-module-1b/index.html',nature='b',dep=False,orig='images-module-1b',name='index',retire=False,control=False,stepper=False,recap=False,sc=False))
main=[x for x in rows if not x['dep']]; dep=[x for x in rows if x['dep']]
def cnt(s): return tuple(sum(1 for x in s if x['nature']==n) for n in 'abc')
def dist(s): return len({(x['orig'],x['name']) for x in s})
A,B,C=cnt(main)
o=[]
w=o.append
w("# Relevé W29 : écrans de la maquette touchés par le retrait de « Je vends moi-même ici »")
w("")
w("Dossier relevé : `maquette/maquette-et-cahier/en-cours/images-module-*/` (chemins ci-dessous relatifs à `en-cours/`). Liste page par page : `releve-maquette.tsv` (chemin, nature, changement). Aucune page modifiée.")
w("La maquette avait des changements non commités d'autres lots pendant la lecture : relancer `outils/extraire.py`, `menus.py`, `classer.py`, `ecrire.py`, `rapport.py` avant d'appliquer.")
w("")
w("## Nombres")
w("")
w("| Nature | Pages à changer | Écrans distincts |")
w("|---|---|---|")
for n,lib in (('a','(a) la case est dessinée'),('b','(b) seul un texte, une frise ou une bande en parle'),('c',"(c) propriétaire privé de vente faute de case")):
    s=[x for x in main if x['nature']==n]
    w("| %s | %d | %d |"%(lib,len(s),dist(s)))
w("| **Total** | **%d** | **%d** |"%(len(main),dist(main)))
w("")
w("- Une page a une seule nature, dans l'ordre a, c, b ; ses autres changements sont sur la même ligne.")
w("- « Écran distinct » : les copies de `images-module-1d` et `1c` comptent avec leur écran d'origine ; les versions « remises » (`images-remises-p1-p2-…`) comptent à part. Un même écran peut figurer dans deux natures.")
w("- En plus : %d copies « Tel qu'il est » (`depart-…`) citent la case ou montrent un propriétaire sans « Caisse » (b %d, c %d) : état de départ, à ne pas redessiner. Le TSV a donc %d lignes."%(len(dep),cnt(dep)[1],cnt(dep)[2],len(rows)))
w("- Écrans à retirer (compris dans les nombres) : %d pages. Index de module à récrire : %d."%(sum(1 for x in main if x['retire']),sum(1 for x in main if x['name']=='index')))
w("- « Je facture moi-même ici » : 0 page. Les écrans du cabinet écrivent « Je vends moi-même ici ».")
w("- Profil : aucune page de profil ne dessine ni ne cite la case.")
w("- Seul autre « moi-même » : `images-module-07/N7.4-…` (déclaration de transport), sans rapport.")
w("")
w("## Ce qui change, par famille")
w("")
w("1. **Équipe de l'établissement** : l'interrupteur de la carte du propriétaire, sa bulle, son mot de passe et « Vous ne vendez pas ici » s'ôtent ; « Caisse » entre au menu.")
w("2. **Création et modification d'un établissement, fiche de gestion (N9.12)** : la carte ou le bloc « Votre vente » s'ôte ; la création passe de 4 à 3 étapes.")
w("3. **Lien d'inscription** (A1 à A3, L1 à L3, pages v2 de `2b`) : l'étape « Votre vente » s'ôte ; 6 étapes deviennent 5 ; L2 se retire.")
w("4. **Panneau du propriétaire** : « Caisse » en tête de « Ventes » ; au tableau de bord, accès rapides « Caisse » et « Nouvelle facture » ; « Nouveau paiement » aux paiements ; « Avoir » au ticket (F6.10).")
w("5. **Transmission de la propriété** : ôter « sauf celui de vendre », « se décoche » et la tâche « Cochez » ; l'ancien propriétaire devenu administrateur reste sans vente ; l'attente des caisses fermées reste.")
w("6. **Cabinet** : le propriétaire facture d'office, sans caisse ni case ; N26.1 reçoit « Nouvelle facture » ; « Caisse » s'ôte des pages du cabinet (lot W28).")
w("7. **Bandes** : toute ligne « Retiré · « Caisse » … » (correction à annuler), « Données fixes · « Caisse » en tête de Ventes » et toute citation de la règle de la case.")
w("8. Chaque page changée demande ses quatre images WebP recapturées.")
w("")
w("## Écrans à retirer")
w("")
for x in main:
    if x['retire']: w("- `%s` : %s"%(x['f'],ch[x['f']].replace("ÉCRAN À RETIRER : ","")))
w("")
w("## À trancher ou à vérifier par Claude")
w("")
w("- F6.10 : la correction proposée n'a plus d'objet pour le propriétaire ; la récrire pour les membres ou retirer l'écran.")
w("- N22.2 et N22.3 (API et webhooks) : l'API est refusée ; les retirer vaut mieux que les redessiner.")
w("- « Caisse » au menu en société suspendue ou établissement cédé (PR5, N23.1-compte-societe-suspendue) : suivre le menu d'un vendeur en lecture seule.")
w("- Transmission : « la proposition attend que les caisses personnelles soient fermées » est gardée ici, l'ancien propriétaire perdant la vente.")
w("- `images-module-1d` : pour les pages « Retiré · « Caisse » », la copie `depart-…` voisine montre « Caisse » au menu ; n'en reprendre que cette entrée, pas « Charges de l'établissement », retirée à dessein.")
w("")
w("## Pages, par nature")
for n,titre in (('a','(a) La case est dessinée'),('b','(b) Seul un texte, une frise ou une bande en parle'),('c','(c) Propriétaire privé de vente faute de case')):
    s=[x for x in main if x['nature']==n]
    w("")
    w("### %s : %d pages"%(titre,len(s)))
    g=collections.OrderedDict()
    for x in s: g.setdefault((montre(x),ch[x['f']]),[]).append(x['f'])
    for (m,c),fs in g.items():
        w("")
        w("**Montre** : %s."%m)
        w("**Change** : %s."%c.rstrip('.'))
        for f in fs: w("- `%s`"%f)
w("")
w("### Copies « Tel qu'il est » (%d, à ne pas redessiner)"%len(dep))
w("")
for x in dep: w("- (%s) `%s`"%(x['nature'],x['f']))
w("")
w("## Hors du relevé (non comptés)")
w("")
w("- `images-remises-p1-p2/` : 10 pages d'origine remises citent la case (A-creation, -bulle, -etape-1, -etape-3, -etape-4, B-cocher-je-vends, B-equipe, C1, C2, C4) ; les pages corrigées à part sont dans `images-module-1d`.")
w("- `site-public/SP2-ce-que-fait-piliqi.html` : « le propriétaire ne vend que là où il coche « Je vends moi-même ici » » : phrase à ôter ou à récrire (page publique).")
w("- `donnees-fixes-des-images.md` l. 47 (Claire D., case cochée) ; `MODULE-1.md`.")
w("- Textes des modules qui citent la case : `LISEZMOI` de `images-module-06`, `07`, `1`, `2`, `22`, `1d` (B, D, E, ECH-W20o) et `images-module-2/TEXTES.md` ; `images-remises-p1-p2/remise.json`.")
w("- Pages du cabinet qui montrent « Caisse » sans citer la case (lot W28) : `images-module-1d/NC3-factures-d-achat-recues-cabinet.html`, `images-module-2c/N2c-reconnaitre-ce-navigateur-etablissement-cabinet.html` et `-apres`, `N2c-retirer-poste-etablissement-cabinet-fenetre.html` et `-apres`.")
w("- La maquette cliquable et la maquette jouable (`maquette/demo`) n'ont pas été relevées.")
w("")
w("## Méthode")
w("")
w("Texte de chaque page HTML extrait et cherché (« moi-même », frise « Votre vente », « sauf celui de vendre ») ; menu de chaque page lu pour trouver le propriétaire d'une entreprise sans « Caisse » dans le panneau d'un établissement ; accès rapides comparés au tableau de bord d'un vendeur ; case repérée par son titre, sa légende ou sa case à cocher. Pages non regardées en image.")
open(OUT+'/releve-maquette.md','w',encoding='utf-8').write('\n'.join(o)+'\n')

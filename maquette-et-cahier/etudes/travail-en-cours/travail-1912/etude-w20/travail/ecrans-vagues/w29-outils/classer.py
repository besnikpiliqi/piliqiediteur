import json, re, os, collections
BASE='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/arbre-9e5a6807/maquette-et-cahier/en-cours'
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/w29-releve'
r=json.load(open('menus.json'))
L='« Je vends moi-même ici »'
RETIRER={'B-cocher-je-vends':"le geste « Cocher » disparaît",'C1-refus-caisse-ouverte':"plus de décochage, donc plus ce refus",
 'C2-refus-mot-de-passe':"plus de case à cocher, donc plus ce refus",'L2-lien-vente':"l'étape « Votre vente » du lien d'inscription disparaît",
 'L2-lien-vente-mot-de-passe':"l'étape « Votre vente » du lien d'inscription disparaît",'A-creation-etape-3':"l'étape « Votre vente » de la création d'un établissement disparaît",
 'N22.3-creer-un-jeton-proprietaire-sans-vente':"cas sans objet (le propriétaire vend) et API publique refusée (api-et-webhooks.md)"}
def nom(f):
    b=os.path.basename(f)[:-5]
    dep=b.startswith('depart-')
    if dep: b=b[7:]
    folder=f.split('/')[0]
    m=re.match(r'^(images-(?:module-\d+[a-d]?(?:-exemples)?|remises-p1-p2))-(.+)$',b)
    if m: return (m.group(1),m.group(2)),dep,True
    return (folder,b),dep,False
rows=[]
for d in r:
    f=d['f']
    text=open('texte/'+f+'.txt',encoding='utf-8').read()
    raw=None
    (orig,name),dep,copie=nom(f)
    lines=text.split('\n')
    corps=text
    moi=bool(re.search(r'moi-?même',text)) and not name.startswith('N7.4-')
    wizard=bool(re.search(r'Étape \d sur \d',text))
    stepper=wizard and bool(re.search(r'^(\d )?Votre vente',text,re.M))
    control=False
    if moi:
        raw=open(os.path.join(BASE,f),encoding='utf-8').read()
        raw=re.sub(r'data:[^"\')\s]+','data:',raw)
        raw=re.sub(r'<aside class="annotation".*?</aside>','',raw,flags=re.S)
        control=bool(re.search(r'<(h[1-6]|legend|label)\b[^>]*>\s*Je vends moi-même ici\s*<',raw)) or bool(re.search(r'\[CASE[^\]]*\] Je vends moi-même ici',text))
    recap=bool(re.search(r'Je vends moi-même ici : cochée|« Je vends moi-même ici » cochée|Vous vendez ici',text))
    who=d.get('who'); nav=d.get('nav') or []
    owner=bool(who and who[1].startswith('Propriétaire'))
    panel=d['bctx']==['Établissement']
    cab=bool(who and ('Cabinet' in who[1] or 'CABINET' in ' '.join(d.get('ten') or [])))
    sans_caisse=owner and panel and not cab and 'Caisse' not in nav
    cab_sans_geste=owner and panel and cab and name.startswith('N26.1-')
    sauf='sauf celui de vendre' in text
    nature=None; ch=[]
    autres_c = name.startswith('N22.3-')
    if not (moi or stepper or sauf or sans_caisse or cab_sans_geste): continue
    if control: nature='a'
    elif sans_caisse or cab_sans_geste or autres_c: nature='c'
    else: nature='b'
    idx = name=='index'
    retire = name in RETIRER
    if retire:
        ch.append("ÉCRAN À RETIRER : "+RETIRER[name]+" ; l'ôter de l'index du module et de ses liens")
    else:
        if control:
            if re.search(r'\[CASE[^\]]*\] Je vends',text) and 'Vous supervisez'.lower() not in text.lower() and name.startswith('A-creation'):
                pass
            if name.startswith('A-creation'):
                ch.append("case ôtée : bloc « Votre vente » (case "+L+", explication « Sans elle, vous supervisez sans vendre », mot de passe qui ne sert qu'à la case)")
            elif name.startswith('A-modification') or name.startswith('N9.12-') or name.startswith('C3-'):
                ch.append("case ôtée : carte « Votre vente » (interrupteur "+L+", sa bulle et son état)")
            else:
                ch.append("case ôtée : interrupteur "+L+" de la carte du propriétaire, sa bulle, son mot de passe et l'état « Vous ne vendez pas ici » ; la carte garde « Tous les droits »")
        if stepper:
            if re.search(r'Étape \d sur 6',text):
                ch.append("ôter l'étape « Votre vente » de la frise et renuméroter (6 étapes deviennent 5 ; « Confirmation » passe de 6 à 5)")
            else:
                ch.append("ôter l'étape « Votre vente » de la frise et renuméroter (4 étapes deviennent 3 ; « Récapitulatif » passe de 4 à 3, « Ensuite : » mis à jour)")
        if recap and not idx:
            ch.append("ôter le bloc « Votre vente » du récapitulatif")
    if sans_caisse and not retire:
        ch.append("propriétaire avec ses gestes de vente : « Caisse » ajouté en tête du groupe « Ventes » du menu")
        h=d.get('h1','')
        if h=='Tableau de bord':
            miss=[x for x in ('Caisse','Nouvelle facture') if x not in d['btn']]
            if miss: ch.append("accès rapides ajoutés comme au tableau de bord d'un vendeur : "+' et '.join('« %s »'%x for x in miss))
        if name.startswith('N6.10-paiements') or name.startswith('N26.20-paiements'):
            ch.append("bouton « Nouveau paiement » ajouté")
        if name.startswith('F6.10-'):
            ch.append("bouton « Avoir » ajouté ; la correction F6.10 ne vise plus le propriétaire : la bande se récrit (le bouton suit l'autorisation « créer un avoir », que le propriétaire a toujours), ou l'écran se retire si elle n'a plus d'objet")
        if name.startswith('N6.10-caisses'):
            ch.append("pas de « Fermer ma caisse » à ajouter (aucune caisse ouverte à son nom sur l'image) : la bande le justifie par là et non plus par la case")
        if name.startswith('N6.10-avoirs'):
            ch.append("bande : il peut rembourser (il encaisse)")
        if name.startswith('N6.10-clotures'):
            ch.append("bande : ôter « sans caisse personnelle à Montreuil »")
    if cab_sans_geste:
        ch.append("cabinet : ajouter le geste de facturation « Nouvelle facture » (le propriétaire facture d'office), sans « Caisse » ; « Devis », « Les caisses » et « Nouveau devis » relèvent du lot W28 (cabinets.md, « Ce que voit un cabinet »)")
    if owner and panel and cab and 'Caisse' in nav and moi:
        ch.append("cabinet : « Caisse » ôté du menu (jamais de caisse dans un cabinet, cabinets.md, « Ce que voit un cabinet » ; lot W28)")
    # textes et bandes
    if 'sauf celui de vendre' in text:
        ch.append("texte : « vous aurez tous les droits … sauf celui de vendre » devient tous les droits, vente comprise ; la phrase sur l'ancien propriétaire (« sauf celles de vente ») reste")
    if 'se décoche : vous la cochez' in text:
        ch.append("texte ôté : « Chaque "+L+" se décoche : vous la cochez vous-même là où vous vendez. »")
    if re.search(r'Cochez « Je vends moi-même ici »',text):
        ch.append("ôter de « À faire en tant que propriétaire » l'entrée « Cochez "+L+" » et son lien « Voir les établissements »")
    if name.startswith('N4.13-transmission'):
        ch.append("bande et fenêtre : garder « la proposition attend que les caisses personnelles soient fermées », ôter « chaque "+L+" se décoche »")
    if re.search(r"Retiré · « Caisse »",text):
        ch.append("bande : supprimer la ligne « Retiré · « Caisse » … » (la correction n'a plus lieu)")
    if name.startswith('N9.8-ecran-rr'):
        ch.append("bande : supprimer « le propriétaire ne voit pas « Caisse » … »")
    if name.startswith('REF-6-'):
        ch.append("bandes à récrire : règle citée et « Données fixes » (le menu du propriétaire a « Caisse » dans chaque établissement)")
    if re.match(r'REF-[12]-',name):
        ch.append("bande « Règle » à récrire : le propriétaire vend d'office dans chaque établissement de sa société")
    if name.startswith('REF-13-'):
        ch.append("bandes « Règle », « Données fixes » et comparaison avec REF-6 à récrire : le propriétaire du cabinet facture d'office, sans case")
    if 'Données fixes · « Caisse » en tête de « Ventes »' in text:
        ch.append("bande « Données fixes · « Caisse » en tête de « Ventes » … » à supprimer")
    if name.startswith('N17.5-honoraires-emettre'):
        ch.append("bande « Données fixes » à récrire : Claire D., propriétaire, facture d'office à Cabinet Exemple · Lyon 2e")
    if name.startswith('N17.5-honoraires-lecture'):
        ch.append("bandes « Ajout » et « Changé » à récrire : émettent le propriétaire et les membres à qui il a coché « Facturer » ; sur l'écran (vu par Paul R.), seul le titre « lecture sans droit de vendre » devient « sans droit de facturer » (le refus affiché dit déjà « émettre une facture »)")
    if name.startswith('N26.20-devis'):
        ch.append("bande : ôter « que la case soit cochée ou non »")
    if name.startswith('N26.20-paiements'):
        ch.append("bande « Nouveau paiement n'est pas montré » à supprimer")
    if name.startswith('N6.10-paiements'):
        ch.append("bande « pas de « Nouveau paiement » » à supprimer (contre-passation gardée)")
    if name.startswith('E11.1-tableau-de-bord-du-proprietaire'):
        ch.append("bande : « propriétaire qui y vend lui-même » reste juste, à alléger")
    if idx and moi:
        m=orig
        t={'images-module-1':"index : retirer les fiches des écrans B-cocher-je-vends, C1, C2 (et A-creation-etape-3) ; récrire les légendes qui disent la case (« Lyon · Les Halles … (décochée) »)",
           'images-module-2':"index : retirer les fiches L2 (« Le lien · étape 5 ») ; récrire la légende de la transmission acceptée (rien à cocher)",
           'images-module-06':"index : récrire la légende F6.10 et les légendes « sans « Fermer ma caisse » » et « sans « Nouveau paiement » » du propriétaire",
           'images-module-09':"index : ôter « « Je vends moi-même ici » » de la légende de la fiche de gestion (N9.12)"}.get(m,"index : récrire les légendes qui citent la case")
        ch.append(t)
    if name=='N22.3-creer-un-jeton-proprietaire-sans-vente': pass
    if not ch:
        ch.append("bande ou texte qui cite la case : à récrire sans elle")
    if moi and d['aside'] and any(re.search(r'moi-?même',a) for a in d['aside']) and not any('bande' in c for c in ch) and not retire:
        ch.append("bande : ôter ou récrire la ligne qui cite "+L)
    rows.append(dict(f=f,nature=nature,ch=' ; '.join(ch),dep=dep,copie=copie,orig=orig,name=name,cab=cab,moi=moi,control=control,stepper=stepper,recap=recap,sc=sans_caisse,retire=retire,h1=d.get('h1',''),who=(who or ['',''])[1]))
json.dump(rows,open('rows.json','w'),ensure_ascii=False)
def stat(sel):
    c=collections.Counter(x['nature'] for x in sel)
    return len(sel), dict(sorted(c.items())), len({(x['orig'],x['name']) for x in sel})
print('tout',stat(rows))
print('hors depart',stat([x for x in rows if not x['dep']]))
print('depart',stat([x for x in rows if x['dep']]))
for n in 'abc':
    s=[x for x in rows if not x['dep'] and x['nature']==n]
    print(n, len(s), sorted({x['name'] for x in s}))

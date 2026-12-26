import re, sys, json, os, csv, collections
BASE='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte'
MAQ='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier'
sys.path.insert(0, BASE+'/outils')
from charger import pages, norm
from regles_ecrans import R
import familles_q as FQ

P={p['f']:p for p in pages()}
tsv={}
with open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/donnees/ecrans-par-partie.tsv') as f:
    for row in csv.DictReader(f, delimiter='\t'):
        tsv[row['chemin']]=row
codes={}
for row in tsv.values():
    codes.setdefault(row['code'], row['partie'])

def base(f): return os.path.basename(f)[:-5]
def dossier(f): return f.split('/')[1]
def source_de(f):
    """chemin d'origine d'une copie 1c/1d"""
    d=dossier(f); n=os.path.basename(f)
    if d in ('images-module-1c','images-module-1d'):
        m=re.match(r'images-module-([0-9]+[a-z]?)-(.+)$', n)
        if m: return f'en-cours/images-module-{m.group(1)}/{m.group(2)}'
    return None
def version_courante(f):
    """renvoie le chemin de la version courante si f est remplacée, sinon None"""
    d=dossier(f); n=os.path.basename(f)
    if d=='images-module-1d': return None
    s=source_de(f) if d=='images-module-1c' else f
    m=re.match(r'en-cours/images-module-([0-9]+[a-z]?)/(.+)$', s or '')
    if m:
        c=f'en-cours/images-module-1d/images-module-{m.group(1)}-{m.group(2)}'
        if c in P: return c
    return None
def nom_utile(f):
    n=base(f)
    m=re.match(r'images-module-[0-9]+[a-z]?-(.+)$', n)
    return m.group(1) if (dossier(f) in ('images-module-1c','images-module-1d') and m) else n

def partie(f):
    if f in tsv: return tsv[f]['partie'], 'liste'
    s=source_de(f)
    if s and s in tsv: return tsv[s]['partie'], 'déduite de l’écran d’origine'
    n=nom_utile(f)
    m=re.match(r'([A-Z]+[0-9]+[a-z]?(?:\.[0-9]+[a-z]?)?)-', n)
    if m and m.group(1) in codes: return codes[m.group(1)], 'déduite du code '+m.group(1)
    return 'hors liste', 'hors liste'

def zone(f):
    p=P[f]; n=nom_utile(f)
    if n.startswith('EM'): return 'e-mail'
    if 'pdf' in n.lower(): return 'PDF'
    if '/site-public/' in f: return 'site public'
    return {'soc':'espace de la société','etab':'établissement','cab':'espace du cabinet','pub':'page publique'}.get(p['sp'], 'autre')

def est_index(f): return os.path.basename(f)=='index.html'
def est_depart(f): return '/depart-' in f
courantes={f for f in P if not est_index(f) and not est_depart(f) and version_courante(f) is None}

# ---------- univers des écrans d'abonnement ----------
exec_noyau={}
PAT=re.compile(r"(?i:formules?\b)|\bEssentielle\b|\bÉtendue\b|\bComplète\b|[Aa]bonnement |[Vv]otre abonnement|factures? de PILIQI|avoirs? de PILIQI|€ HT par (mois|établissement)|factures en plus|comptes en plus|Mon forfait|votre forfait|ce qui lui sert|sur devis")
FAUX=re.compile(r"Formule d'arrondi|Formule du barème|arrondi par la formule|Formule chambre|formule garde ses composants|Formule à prix unique|Composants de la formule|Part de la formule|comme une formule|Abonnements et logiciels|Abonnement du logiciel|Abonnement au logiciel|sur les abonnements de|Abonnement, (octobre|novembre)|Abonnement téléphone|Abonnements \(caisse|Abonnement de maintenance|Entretien|Formule de l'établissement : euro|Étendue du mandat|Abonnement du 09/10")
def lignes_noyau(f):
    p=P[f]; L=[]
    for z in 'vc':
        for l in norm(p[z]).split('\n'):
            if PAT.search(l) and not FAUX.search(l) and l.strip()!='Abonnement': L.append(l.strip())
    return L
noyau={f for f in P if not est_index(f) and lignes_noyau(f)}
forces=set()
for f in P:
    if est_index(f): continue
    n=nom_utile(f); s=source_de(f) or f; d=dossier(s)
    if d=='images-module-24' or d=='site-public' or re.match(r'(N13\.5|N24\.9|N25\.(4|16|18|21)|EM25\.9|R25\.2|N11\.(1-tenue-sortie|15)|N6\.11|N1\.[13]-|N11-cond|N2b-apercu)', n) or P[f]['on'][:1] in (['Abonnement'],['Abonnements']):
        forces.add(f)
univers=noyau|forces

# motifs d'écarts (faux amis)
FAUX_AMIS=[
 (r'E3\.11-|E15\.2|F15\.6|F15\.7|N15\.|N16\.1|R16\.|E17\.2|F17\.|N17\.|R17\.|F18\.|F20\.|N13\.1-|F21b\.2|F14\.|F26\.|N26\.1-', 'honoraires du cabinet ou loyer « … € HT par mois », sans rapport avec l’abonnement'),
 (r'N3\.5|F3\.15|E3\.8|N3\.', 'réglages fiscaux (crédit de TVA, régimes) : « abonnement » ou « formule » sans rapport avec l’abonnement à PILIQI'),
 (r'E8\.5|N8\.2-', 'formule d’hébergement d’un produit (hôtel)'),
 (r'REF-', 'page de référence des menus, sans texte de formule à changer'),
 (r'E26\.6', 'journal d’audit : heure répétée, sans formule'),
 (r'N21\.10', 'contrat de sous-traitance : mention générique de l’abonnement, sans formule'),
 (r'E10\.5|N18\.1|R18\.1|N6\.8|N3\.1-', 'acomptes d’impôt ou d’acompte de vente, sans rapport'),
 (r'N6\.11-ventes|N11\.15-a-faire-plafond|N11\.15-faire-r-lemoine-sans-rappel|N13\.5-invitation-cabinet-refusee|N13\.5-invitation-du-cabinet-(adresse|cabinet-suspendu|lien)|N25\.4-fiche-societe-jamais', 'même numéro d’écran qu’une page à changer, mais aucune formule ni prix dans celle-ci'),
]
ecrans=[]; autres=collections.defaultdict(list); ecartees=collections.defaultdict(list)
nonclasses=[]
for f in sorted(univers):
    court=f[len('en-cours/'):]
    if est_depart(f): ecartees['copie « avant » (depart-*) : jamais modifiée'].append(court); continue
    n=nom_utile(f)
    cur=version_courante(f)
    regle=None
    for motif,fam,montre,chg,act,nv in R:
        if re.search(motif, n): regle=(fam,montre,chg,act,nv); break
    if regle is None or (cur is None and dossier(f) not in ('images-module-24',) and re.search(FAUX_AMIS[0][0],n)):
        amis=next((m for motif,m in FAUX_AMIS if re.search(motif,n)), None)
        if amis: ecartees[amis].append(court); continue
        nonclasses.append((f, lignes_noyau(f)[:2])); continue
    fam,montre,chg,act,nv=regle
    part,src=partie(f)
    v=norm(P[cur or f]['v']).replace('\u202f',' ').replace('\xa0',' ')
    montant=re.search(r'(?<![\d ])(308,12|294,00|270,00|245,28|100,80|143,08|58,80) ?€',v)
    if re.match(r'N1\.[13]-',n) and 'compris dans votre formule' not in v:
        ecartees['même numéro d’écran qu’une page à changer, sans texte de formule à l’image'].append(court); continue
    if n.startswith('E3.5-menu-de-la-societe-version'):
        ecartees['« 2 comptes en plus du vôtre » : décompte des comptes de l’équipe, sans formule ni prix'].append(court); continue
    if cur:
        autres[(cur[len('en-cours/'):], act)].append(court); continue
    if fam=='Établissements' and not re.match(r'N1\.',n) and 'formule' not in v:
        chg,act,montre='Aucune formule à l’écran ; la caisse de l’établissement est traitée par W27.','aucun changement','Écran des établissements : « compté dans votre abonnement », dernier jour compté, sans formule.'
    if re.match(r'E24\.(7|10)-',n):
        if montant: act,chg='modifier','Montant de la facture de PILIQI à recalculer ; « Importer en charge » seulement avec la fonction « Charges ».'
        else: act,chg,montre='aucun changement','Rien à l’image (la règle « sans charges » d’abonnements.md, sur les factures de PILIQI, devient « sans la fonction Charges »).','Facture de PILIQI à attribuer ou factures de PILIQI après le départ, sans montant ni formule.'
    if fam=='Abonnement : à faire et états':
        if montant: act,chg,montre='modifier','Montants des factures de PILIQI à recalculer ; le reste ne change pas.','Écran avec un montant de facture de PILIQI ('+montant.group(1)+' €), sans formule nommée.'
        else: chg,montre='Aucune formule ni montant de facture de PILIQI à l’écran : rien à changer.','Mention générique de l’abonnement (moyen de paiement, suspension, résiliation, départ, actes de l’éditeur).'
    if n.startswith('N24.5-reactiver-refus') and 'Complète' in v:
        act,chg,montre='modifier','La page « Abonnement » en fond suit la carte (forfait, fonctions, montants) ; le refus ne change pas.','Refus de réactiver, posé sur la page « Abonnement » (Formule Complète, 84,00 € HT).'
    if fam=='Établissements' and re.match(r'N1\.',n): montre='« … et l’établissement compris dans votre formule ne changent pas. »'
    rec={'chemin':court,'partie':part,'partie_source':src,'zone':zone(f),'famille':fam,'montre':montre,'changement':chg,'action':act}
    if nv: rec['ecrans_nouveaux']=nv
    ecrans.append(rec)
if nonclasses:
    print('NON CLASSES', len(nonclasses))
    for x in nonclasses: print(x)
    sys.exit(1)
# écrans courants dont seule une ancienne version est dans l'univers
listes={e['chemin'] for e in ecrans}
manque=[c for (c,a) in autres if c not in listes]
assert not manque, manque

# pages index : jamais des écrans
idx=sorted(f[len('en-cours/'):] for f in P if est_index(f) and (PAT.search(norm(P[f]['v']))))
ecartees['page d’index d’une galerie (pas un écran)']=idx

familles=FQ.familles(P, courantes)
autres_versions=[{'version_courante':c,'action':a,'anciennes_versions_gardees_telles_quelles':sorted(v)} for (c,a),v in sorted(autres.items())]
comptes=collections.Counter(e['action'] for e in ecrans)
data={
 'releve':'ecrans',
 'date':'2026-12-22',
 'instantane':'La maquette change pendant le relevé (lots W26, W27, W28) : relevé de l’état lu le 22/12/2026. Le fichier de décision a reçu la consigne « Stock » pendant le relevé : prise en compte.',
 'pages_lues':len(P),
 'comptes':{
   'ecrans_releves':len(ecrans),
   'a_modifier':comptes['modifier'],
   'attendent_W28_cabinet':comptes['attend W28'],
   'sans_changement_d_image':comptes['aucun changement'],
   'ecrans_nouveaux':sum(1 for n in FQ.NOUVEAUX if 'remplace' not in n),
   'ecrans_remplacants':sum(1 for n in FQ.NOUVEAUX if 'remplace' in n),
   'questions':len(FQ.QUESTIONS),
   'anciennes_versions':sum(len(x['anciennes_versions_gardees_telles_quelles']) for x in autres_versions),
   'ecartees':sum(len(v) for v in ecartees.values()),
 },
 'ecrans':ecrans,
 'ecrans_nouveaux':FQ.NOUVEAUX,
 'familles_par_fonction':familles,
 'questions':FQ.QUESTIONS,
 'autres_versions':autres_versions,
 'ecartees':[{'motif':k,'chemins':v} for k,v in ecartees.items()],
}
ecrans=data['ecrans']; familles=data['familles_par_fonction']
with open(BASE+'/releve-ecrans.json','w') as f: json.dump(data,f,ensure_ascii=False,indent=1)

# ---------- version lisible ----------
L=[]; w=L.append
c=data['comptes']
w('# Passage à la carte : relevé des écrans (22/12/2026)')
w('')
w('Maquette : `'+MAQ+'/en-cours` ('+str(len(P))+' pages lues). '+data['instantane'])
w('')
w('## Comptes')
w('')
w(f"- Écrans relevés un par un (version courante) : {c['ecrans_releves']}, dont {c['a_modifier']} à modifier, {c['attendent_W28_cabinet']} qui attendent la page d’abonnement des cabinets (W28) et {c['sans_changement_d_image']} sans changement d’image.")
w(f"- Écrans vraiment nouveaux à dessiner : {c['ecrans_nouveaux']} ; dessins qui remplacent un écran existant (ou déjà prévu par W27) : {c['ecrans_remplacants']}.")
w(f"- Anciennes versions gardées telles quelles : {c['anciennes_versions']}. Pages écartées : {c['ecartees']}.")
w(f"- Questions : {c['questions']}.")
w('- Familles par fonction (dernière partie) : les écrans qui portent chaque fonction ; leur image ne change pas pour une société qui a la fonction.')
w('')
w('## Règles de lecture')
w('')
w('- Modèle : la page v8 de l’éditeur, corrigée (caisse en option hors du plafond, cabinet à part, plus de 500 factures sur devis, ajout tout de suite et retrait au mois suivant, « Comptabilité » grisée au micro).')
w('- Case « Stock » (consigne du 22/12) : `proposition-stock/abonnements-a-la-carte-v9-stock.html`, proposition montrée à l’éditeur, pas encore acceptée. « Stock et fidélité » y devient « Stock » (5 € HT, prix à confirmer) ; « Acheter et stocker » devient « Acheter » ; la remise de fidélité passe dans « Vendre » ; « Garder » est complété (fichiers préparés 7 jours, pièces sans limite de place, 10 Mo au plus par fichier) ; les lignes de caisse quittent le forfait. Une ligne n’est jamais à la fois dans le forfait et dans une case payante.')
w('- « Partie » vient de `ecrans-par-partie.tsv` ; « déduite » quand la page n’y est pas.')
w('- Les caisses (compte, prix, écrans N24.15 à N24.19 et les 160 pages touchées) sont dans l’étude W27 (`../W27/etude-ecrans.md`) ; la carte y ajoute : caisse hors du plafond de 79 €.')
w('')
w('## Écarts trouvés à corriger partout')
w('')
for t in FQ.ECARTS: w('- '+t)
w('')
w('## Écrans nouveaux à dessiner (« remplace » : pas compté comme nouveau)')
w('')
w('| N° | Écran | Départ | Ce qu’il montre |')
w('|---|---|---|---|')
for n in FQ.NOUVEAUX:
    w(f"| {n['id']} | {n['nom']}{(' (remplace '+('`'+n['remplace']+'`' if n['remplace'].startswith('images') else 'l’'+n['remplace'])+')') if 'remplace' in n else ''} | {n['depart']} | {n['montre']} |")
w('')
w('## Écrans existants, par famille')
for titre,act in (('À modifier','modifier'),('Attendent la page des cabinets (W28)','attend W28'),('Sans changement d’image','aucun changement')):
    w(''); w('## '+titre)
    groupes=collections.OrderedDict()
    for e in ecrans:
        if e['action']!=act: continue
        groupes.setdefault((e['famille'],e['montre'],e['changement']),[]).append(e)
    for fam in sorted(set(k[0] for k in groupes)):
        w(''); w('### '+fam)
        for k,v in groupes.items():
            if k[0]!=fam: continue
            w('')
            w('Montre : '+k[1])
            w('')
            w('Change : '+k[2])
            w('')
            for e in v:
                extra=(' ; nouveaux : '+', '.join(e['ecrans_nouveaux'])) if e.get('ecrans_nouveaux') else ''
                w(f"- `{e['chemin']}` (partie {e['partie']}{'' if e['partie_source']=='liste' else ', '+e['partie_source']}{extra})")
w('')
w('## Questions')
w('')
for q in FQ.QUESTIONS:
    w(f"- **{q['id']}. {q['question']}** Option recommandée (décision de Claude, option recommandée) : {q['option_recommandee']} Écrans : {q['ecrans']}")
w('')
w('## Familles par fonction')
w('')
w('Écrans courants qui portent chaque fonction (hors anciennes versions et pages « avant »). Pour une société sans la fonction, l’entrée de menu et les boutons disparaissent (ou la page reste en lecture après un retrait) ; les images à ajouter sont dans « Écrans nouveaux ».')
for fa in familles:
    w(''); w(f"### {fa['fonction']} ({fa['prix']}) : {fa['nombre']} pages")
    w('')
    w(fa['sans_la_fonction'])
    w('')
    par=collections.OrderedDict()
    if fa['chemins_cabinet']: w(f"Dont {fa['nombre_cabinet']} pages de dossier du cabinet (onglet de la fonction) : "+', '.join('`'+x+'`' for x in fa['chemins_cabinet'])); w('')
    for ch in fa['chemins']:
        d,nom=ch.rsplit('/',1); par.setdefault(d,[]).append(nom[:-5])
    for d,v in par.items():
        w(f"- `{d}/` : "+', '.join(v))
w('')
w('## Anciennes versions, gardées telles quelles')
w('')
for a in autres_versions:
    w(f"- `{a['version_courante']}` remplace : "+', '.join('`'+x+'`' for x in a['anciennes_versions_gardees_telles_quelles']))
w('')
w('## Pages écartées')
for k,v in ecartees.items():
    w(''); w(f"### {k} ({len(v)})"); w('')
    w(', '.join('`'+x+'`' for x in v))
open(BASE+'/releve-ecrans.md','w').write('\n'.join(L)+'\n')
print(json.dumps(data['comptes'],ensure_ascii=False))
for fa in familles: print(fa['fonction'], fa['nombre'])

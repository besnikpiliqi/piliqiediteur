import json, re, csv, collections
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
J=json.load(open(P+'/donnees/parties/etablissement/tableau-de-bord.ecrans.json',encoding='utf-8'))
EX=json.load(open('extras.json',encoding='utf-8'))
H=list(csv.DictReader(open('/tmp/claude-0/s/776445562285/scratchpad/historique/parties/boutons-par-ecran.tsv',encoding='utf-8'),delimiter='\t'))
# boutons de E12.6 : partie de la page où ils paraissent
e126=collections.defaultdict(set)
for r in H:
    if r['écran'].startswith('E12.6'):
        e126[(r['libellé du bouton'],r['cible'])].add(r['partie de l’écran'])
PAGE={r['chemin'].split('/')[-1]:r['partie'] for r in csv.DictReader(open(P+'/donnees/ecrans-par-partie.tsv',encoding='utf-8'),delimiter='\t')}
FILTRE=re.compile(r'^(Tout|Urgent|En attente|Pour information)\d+$')
DOC=re.compile(r'^(TK|FAC|AV|ACH|DEV)-[A-Z]+-\d{4}-\d+')
def code(e,b):
    l=b['libelle']; c=b['cible']; s=b['sorte']
    if e=='E12.6' and l!='(sans libellé)':
        pp=PAGE.get(b['premiere_page'].split('/')[-1],'?')
        if pp!='etablissement/tableau-de-bord':
            return 'X·'+pp
    if l=='(sans libellé)': return 'A1'
    if l.startswith('En savoir plus'): return 'A2'
    if FILTRE.match(l): return 'A3'
    if l=='Voir les chiffres': return 'A4'
    if l=='Type du graphique': return 'A5'
    if l=='Tout cocher': return 'A6'
    if l=='Fermer': return 'A7'
    if l=='Ouvrir la fiche' or (l=='Voir' and c.startswith('N4.6')): return 'L1'
    if l=='Anonymiser les fiches cochées': return 'W2'
    if l=='Garder': return 'W3'
    if s=='hors' and l in ('Les caisses','Nouveau devis','Voir'): return 'N14'
    if l=='Déconnexion': return 'N1'
    if l=='Caisse': return 'N2'
    if l=='Nouvelle facture': return 'N3'
    if l=='Nouveau devis': return 'N4'
    if l=='Facture d’achat': return 'N5'
    if l in ('Les caisses','Ma caisse','Fermer ma caisse'): return 'N6'
    if DOC.match(l): return 'N7'
    if l=='Toutes les factures': return 'N8'
    if l=='Voir les factures à encaisser': return 'N9'
    if l=='Produits en stock bas' or c.startswith(('E5.2','E19.2')) or (c.startswith(('E5.1','N26.20 · Produits')) and l not in ('Voir',)): return 'N10'
    if l=='Voir les avoirs': return 'N11'
    if l in ('Émettre','Facturer','Valider','Compter','Répondre'): return 'N13'
    if l=='Ouvrir la demande': return 'N12n'
    if l=='Voir les retenues': return 'N12g'
    if l=='Voir':
        k=c.split(' · ')[0]
        if k in ('E6.2','E6.9','E4.10','E9.3','F6.10'): return 'N12a'
        if k in ('E7.1','E7.2','F7.8') or 'Devis' in c: return 'N12b'
        if k in ('E5.4','E5.6','E9.6','N9.3','X9.0','F5.18','E4.11'): return 'N12c'
        if k in ('E5.1','E19.1','E5.11') or 'Produits' in c: return 'N12d'
        if k in ('E6.4','E6.10','E7.7','E8.4','C9.1') or 'Avoirs' in c: return 'N12e'
        if k in ('E6.6','E8.9','N6.10') or 'caisses' in c: return 'N12f'
        if k=='N8.1': return 'N12h'
        if k=='N8.10': return 'N12i'
        if k=='N8.7': return 'N12j'
        if k=='N15.5': return 'N12k'
        if k=='N7.5': return 'N12l'
        if k=='E12.4': return 'N12m'
    return '??'
# cible attendue par le code pour signaler l'écart de la maquette
ATTENDU={'N8':('E6.2',),'N9':('E6.2',),'N12a':('E6.2','E9.3','F6.10'),'N12e':('E6.4','E7.7','E8.4','C9.1','N6.10','N26.20'),'N3':('E6.9','E4.10','E8.3','E9.5','F7.1'),'N13':None}
ROLE={'C21b.1':'responsable (Montreuil)','E11.1':'responsable (deux établissements) ; propriétaire, avec la carte d’un graphique','E11.2':'vendeur (« Mes ventes »)','E12.6':'propriétaire qui ne vend pas, établissement « Objets d’occasion »','E15.6':'responsable','E19.5':'responsable (aussi tout compte qui ajuste le stock)','E22.9':'administrateur de tous les établissements','E23.9':'propriétaire ; responsable','E3.8':'propriétaire, territoire de la TVA, régime non choisi','E4.1':'responsable','E5.11':'compte qui voit les achats','E7.9':'responsable','E8.10':'responsable (Chantiers, Hébergement, Location)','E9.8':'compte qui voit les factures','F11.1':'responsable ; vendeur','F11.10':'responsable (aucune vue du cabinet)','F11.2':'responsable ; vendeur','F11.3':'responsable','F12.14':'responsable, établissement sans « Objets d’occasion »','N15.5':'tout compte qui voit la pièce','N26.1':'propriétaire du cabinet, dans l’établissement où il facture','N4.6':'propriétaire ou responsable (qui peut anonymiser)','N6.15':'responsable (Lyon)','N7.5':'responsable (Preuves et visas) ; observateur (tableau de bord)','N9.8':'propriétaire qui ne vend pas (Rennes, Chantiers)'}
ETAT={'C21b.1':'« À faire » : demande notée d’une personne, fiches à anonymiser','E11.1':'complet ; sans « Je vends moi-même ici » ; carte d’un graphique','E11.2':'vendeur sans encaissement : pas de factures à encaisser','E12.6':'dépôts à rendre, à prolonger, à régler','E15.6':'question du comptable sur une pièce','E19.5':'inventaire à onze mois (en attente), à douze mois (urgent), stock','E22.9':'demande de données personnelles ; carte de jeton d’API (à ne pas coder)','E23.9':'entrées du paiement par lien (compte à reconnecter : propriétaire seul)','E3.8':'carte « Choisir le régime de TVA de la société »','E4.1':'carte « Fiches à anonymiser »','E5.11':'stock à surveiller et valeur du stock','E7.9':'rétractation : avoir et remboursement ; groupe « Preuves et visas »','E8.10':'retenue échue, attestation, taxe de séjour, dépôt de garantie à rendre','E9.8':'facture électronique rejetée ou refusée','F11.1':'« Déconnexion » hors des raccourcis','F11.10':'aucune vue du cabinet dans l’établissement','F11.2':'« À faire » et « À surveiller » à part','F11.3':'chiffres lus des totaux du jour','F12.14':'menu sans « Occasions »','N15.5':'liste des pièces questionnées','N26.1':'établissement d’un cabinet : « Honoraires », jamais de caisse ni de devis','N4.6':'fenêtre avec des fiches ; vide','N6.15':'vue du responsable','N7.5':'quatre groupes ; lecture seule (société suspendue) ; rien à suivre ; observateur','N9.8':'propriétaire qui ne vend pas : pas de « Caisse »'}
out=[]; tot=0; tot_ours=0; tot_x=0; extras_tot=0; unk=[]
cnt=collections.Counter()
for e in J['ecrans']:
    c=e['code']; bs=e['boutons']; tot+=len(bs)
    pages=', '.join('`'+p['chemin'].split('/')[-1].replace('.html','')+'`' for p in e['pages'])
    titre=e['pages'][0]['titre']
    out.append(f"### {c} · {titre} · {len(bs)} boutons\n")
    out.append(f"- Pages ({len(e['pages'])}) : {pages}.")
    out.append(f"- Qui le voit : {ROLE.get(c,'')}. États : {ETAT.get(c,'')}.")
    groups=collections.OrderedDict()
    for b in bs:
        g=code(c,b)
        if g=='??': unk.append((c,b['libelle'],b['cible']))
        cnt[g]+=1
        if g.startswith('X·'): tot_x+=1
        else: tot_ours+=1
        lab=b['libelle']
        if b['sorte']=='hors' and g not in ('N14',): lab+=' (désactivé)'
        cib=b['cible'].split(' · ')[0] if b['cible'] else ''
        if g in ('N8','N9','N3','N12a','N12e','N4','N5','N6','N7','N10','N11','N12b','N12c','N12d','N12f','N13') and cib:
            lab+=f' → {cib}'
        if g=='A4' and cib: lab+=f' (maquette : {cib})'
        groups.setdefault(g,[]).append(lab)
    order=sorted(groups, key=lambda g:(g[0]!='A', g[0]!='L', g[0]!='W', g[0]!='N', g))
    for g in order:
        out.append(f"- {g} ({len(groups[g])}) : " + ' · '.join(groups[g]) + '.')
    ex=EX.get(c,{})
    if ex:
        n=sum(ex.values()); extras_tot+=n
        def gx(k):
            if k.startswith('Voir → '): return {'factures':'N12a','devis':'N12b','achats':'N12c','stock':'N12d','avoirs':'N12e','caisses':'N12f'}[k[7:]]
            if k.startswith('filtre de la page'): return 'A9'
            if k.startswith('case d’une fiche'): return 'A10'
            if k.startswith('ligne d’un document'): return 'N7'
            if k.startswith('n° '): return 'N7'
            if k.startswith('nom d’un produit'): return 'N10'
            if '(filtre)' in k: return 'A3'
            if k=='BarresLignes': return 'A5'
            return {'Caisse':'N2','Nouvelle facture':'N3','Nouveau devis':'N4','Facture d’achat':'N5','Les caisses':'N6','Toutes les factures':'N8','Voir les factures à encaisser':'N9','Produits en stock bas':'N10','Voir les avoirs':'N11','Voir':'N12','Voir les retenues':'N12g','Ouvrir la demande':'N12n','Ouvrir le jeton':'N12o','Émettre':'N13','Facturer':'N13','Valider':'N13','Reprendre':'N13','Relancer':'N13','Noter':'N13','Reconnecter':'N13','Jeu PS5 (occasion)':'N10'}.get(k,'??')
        parts=[]
        for k,v in sorted(ex.items()):
            g=gx(k)
            if g=='??': unk.append((c,'extra',k))
            kk='« Type du graphique »' if k=='BarresLignes' else k
            parts.append(f"{kk} ×{v} ({g})")
        out.append(f"- Dessinés hors du relevé ({n}) : " + ' · '.join(parts) + '.')
    out.append('')
res='\n'.join(out)
open('annexe_ecrans_corps.md','w',encoding='utf-8').write(res)
print('total',tot,'ours',tot_ours,'x',tot_x,'extras',extras_tot,'len',len(res))
print('unk',unk)
print(sorted(cnt.items()))

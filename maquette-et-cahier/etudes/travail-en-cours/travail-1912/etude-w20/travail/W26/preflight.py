import sys,re,json
sys.path.insert(0,'.')
import barres as B
EC=B.EC+'/'
lot=json.load(open('../../lots/W26a.json'))
for e in lot['ecrans']:
    s=open(EC+e['cadre']).read()
    p=B.P(s); p.feed(s)
    _,bs,_=B.barres_src(s)
    bs=[b for b in bs if not b['note']]
    b=bs[0]
    bn=[n for n in p.nodes if n['start']==b['start']][0]
    par=bn['parent']
    main=[n for n in p.nodes if n['tag']=='main'][0]
    pm=[c for c in main['children'] if 'page-m1' in B.classes(c)]
    aside=[n for n in p.nodes if n['tag']=='aside' and 'annotation' in B.classes(n)]
    voiles=[n for n in p.nodes if ('voile' in ' '.join(B.classes(n)).split() or any(c.startswith('voile') for c in B.classes(n)) or n['attrs'].get('role') in ('dialog','alertdialog','menu','listbox'))]
    toast=[c for c in set(sum((B.classes(n) for n in p.nodes if n['start']>main['start']),[])) if re.search('toast|reussite|palette|ouvert',c)]
    print(e['id'],b['tag'],len(bs),B.classes(par),par['parent'] is pm[0] if pm else None,len(pm),
          'roles',len(re.findall('<p class="roles-ici13">',s)),s.find('<p class="roles-ici13">')>b['end'],
          'aside',[(a['start']<main['start'] or a['start']>main['end'], a['parent']['tag']) for a in aside],
          'pm_after_par',len([c for c in (pm[0]['children'] if pm else []) if c['start']>par['end']]),
          'voile',[ (n['tag'],n['attrs'].get('class'),n['parent']['tag'],n['start']>main['end']) for n in voiles if not (n['parent'] and any(x in voiles for x in [n['parent']]))],
          toast, '.vide14' in s, len(main['children']), [c['tag']+'.'+'.'.join(B.classes(c)) for c in main['children'][1:]])

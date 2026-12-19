import json,sys
d=json.load(open('/tmp/claude-0/s/776445562285/scratchpad/consolidation/D-travail/sel.json'))
f=sys.argv[1]
for e in d:
  hits=[o for o in e['ou'] if o['fichier']==f]
  if not hits: continue
  if e['classe']=='loi-a-relire': 
    print('=====',e['id'],e['classe'],'(ignoré)',e['resume']); continue
  print('=====',e['id'],e['classe'],e['sorte'],e['points'],e['gravite'])
  print('RESUME:',e['resume'])
  print('OPTION_A:',e['option_a'])
  print('DISPARAIT:',e['disparait'])
  print('NOTE:',e.get('note'))
  for k in e:
    if k not in ('id','classe','sorte','points','gravite','resume','option_a','disparait','note','ou','fichiers','option_b','abonnements','source_loi','loi_a_relire'): print(k.upper()+':',e[k])
  for o in e['ou']:
    mark='***' if o['fichier']==f else '   '
    print(mark,'OU',o['fichier'],o['mode'],o.get('ligne'),'section=',o.get('section'))
    if o['fichier']==f:
      print('     ACTUELLE:',o.get('ligne_actuelle'))
      if o.get('texte_consolide'): print('     CONSOLIDE:',o.get('texte_consolide'))
      for k in o:
        if k not in ('fichier','mode','ligne','section','ligne_actuelle','texte_consolide'): print('    ',k,o[k])
  print()

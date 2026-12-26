import json,glob,os
TW='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20d/'
L=[];C=[]
for f in sorted(glob.glob(TW+'liens-*.json')): L+=json.load(open(f))
for f in sorted(glob.glob(TW+'crees-*.json')): C+=json.load(open(f))
json.dump(L,open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/W20d-liens.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(C,open(TW+'crees-tout.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(L),'liens',len(C),'pages')

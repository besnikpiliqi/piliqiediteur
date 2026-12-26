import json
R='/tmp/claude-0/s/776445562285/scratchpad/consolidation/'
FO=R+'nouveau/abonnements-formules.md'
JA=R+'journal/abonnements.md.json'; JF=R+'journal/abonnements-formules.md.json'
fo=open(FO,encoding='utf-8').read()
lignes=fo.split('\n')
pos=[i for i,l in enumerate(lignes,1) if l.startswith("- Une formule propre à une société porte l'identifiant")]
assert pos==[35], pos
del lignes[34]
i34=[i for i,l in enumerate(lignes) if l.startswith('- Devis de 500 factures ou plus par mois')]
assert i34==[33], i34
old=lignes[33]
fin="sur la page publique, le bouton mène à « Aide et contact » (décision de Claude, option recommandée, 19/12/2026, QM173 ; décision de Claude, option recommandée, 19/12/2026, S097, question posée à l'éditeur)."
assert old.endswith(fin), old
lignes[33]=old[:-len(fin)]+("sur la page publique, le bouton mène à « Aide et contact » ; la formule propre porte l'identifiant de cette société, "
  "et la page publique, l'écran « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais, "
  "par un filtre explicite et testé (voir « Administration de l'éditeur », « Une formule propre à une société ») "
  "(décision de Claude, option recommandée, 19/12/2026, QM173 ; décision de Claude, option recommandée, 19/12/2026, S097, question posée à l'éditeur ; "
  "isolation de la formule propre : décision de Claude, option recommandée, 19/12/2026, S133).")
open(FO,'w',encoding='utf-8').write('\n'.join(lignes))
def decale(ref):
    if not ref: return ref
    f,l=ref.rsplit(':',1); l=int(l)
    if f=='abonnements-formules.md' and l>35: l-=1
    return f'{f}:{l}'
ja=json.load(open(JA,encoding='utf-8')); jf=json.load(open(JF,encoding='utf-8'))
jf['nouvelles_sans_ancienne']=[n for n in jf['nouvelles_sans_ancienne'] if n['nouvelle']!='abonnements-formules.md:35']
for j in (ja,jf):
    for a in j['anciennes']:
        a['nouvelle']=decale(a.get('nouvelle'))
    for n in j['nouvelles_sans_ancienne']:
        n['nouvelle']=decale(n['nouvelle'])
for a in jf['anciennes']:
    if a['ligne']==64:
        assert a['nouvelle']=='abonnements-formules.md:34', a
        a['S']=['S097','S133']
json.dump(ja,open(JA,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump(jf,open(JF,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('ok')

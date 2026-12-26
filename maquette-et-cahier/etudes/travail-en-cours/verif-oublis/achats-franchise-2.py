R='/home/user/piliqiediteur/.claude/rules/'; S='/tmp/claude-0/s/776445562285/scratchpad/'
def ed(p,*xs):
    s=open(p,encoding='utf-8').read()
    for a,b in xs:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s); print(p[-50:],len(xs))
ed(R+'etablissement/factures-d-achat.md',('la TVA d\'un autre pays qu\'écrit la facture et celle payée à la douane, jamais déductibles, entrent dans le coût du stock','la TVA d\'un autre pays qu\'écrit la facture, saisie comme toute TVA de facture, et celle payée à la douane, saisie avec les droits, jamais déductibles, entrent dans le coût du stock'))
ed(S+'plan-parties/tables/factures_achat.md',
 (', dont une date est à venir, ou, en franchise en base, une acquisition intracommunautaire ou une importation',', ou dont une date est à venir'),
 ('refuse de valider un achat sans ligne, dont un fichier est encore en contrôle, ou','refuse de valider un achat sans ligne, dont un fichier est encore en contrôle, ou') if 0 else ('| droits recopiés de la déclaration, répartis dans le coût des lignes |','| droits recopiés de la déclaration, et TVA payée à la douane quand elle ne se déduit pas, répartis dans le coût des lignes |'),
 ('| TVA d\'un autre État membre écrite sur la facture : ni déductible, ni dans le coût |','| TVA d\'un autre État membre écrite sur la facture, à régulariser : ni déductible, ni dans le coût ; 0 dans un régime où aucune TVA ne se déduit, où elle est la TVA de la facture |'),
 ('| TVA française écrite sur la facture |','| TVA écrite sur la facture, hors celle d\'un autre pays à régulariser |'))

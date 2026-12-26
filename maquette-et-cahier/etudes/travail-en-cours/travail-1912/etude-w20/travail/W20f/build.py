# Pilote : reconstruit toutes les pages du lot W20f dans un seul processus et écrit la liste des liens.
import sys, json
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20f')
import lib
import e_menus, e_dossiers, e_journal, e_banque, e_pieces, e_cabinet
groupes = [e_menus, e_dossiers, e_banque, e_journal, e_pieces, e_cabinet]
for g in groupes:
    for f in g.REG:
        f()
liens = lib.liens
# libellés doublons exacts
vus = set()
sortie = []
for l in liens:
    sortie.append(l)
json.dump(sortie, open(lib.W + 'lots/W20f-liens.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(sortie), 'liens')

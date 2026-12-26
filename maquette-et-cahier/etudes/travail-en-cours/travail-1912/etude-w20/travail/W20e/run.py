import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20e')
import lib, a1, a2
mods=[a1,a2]
try:
    import a3; mods.append(a3)
except ImportError: pass
try:
    import a4; mods.append(a4)
except ImportError: pass
for m in mods: m.build()
lib.save_liens()
print(len(lib.LIENS),'liens')

import re,collections
from charge import *
d=charge()
def cur(f): return f not in anciennes and '/depart-' not in f
import os
M='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
def cur2(f):
    if not cur(f): return False
    m=re.match(r'(images-module-[\w-]+?)/(.+)$',f)
    if m and m.group(1)!='images-module-1d' and ('images-module-1d/%s-%s'%(m.group(1),m.group(2))) in d: return False
    return True
C=[f for f in d if cur2(f)]

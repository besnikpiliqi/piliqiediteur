"""Montre, mot à mot, ce qui diffère entre le texte d'écran d'une page de référence et celui d'autres pages (ecrans88.json)."""
import difflib
import json
import sys

E = json.load(open('/tmp/claude-0/s/776445562285/scratchpad/etude-abonnements/ecrans88.json'))
ref = E[sys.argv[1]]['ecran'].split()
for rel in sys.argv[2:]:
    t = E[rel]['ecran'].split()
    print('=====', rel.split('/')[-1])
    sm = difflib.SequenceMatcher(None, ref, t, autojunk=False)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            continue
        print('  %s [-%s-] {+%s+}' % (op, ' '.join(ref[a1:a2])[:300], ' '.join(t[b1:b2])[:600]))

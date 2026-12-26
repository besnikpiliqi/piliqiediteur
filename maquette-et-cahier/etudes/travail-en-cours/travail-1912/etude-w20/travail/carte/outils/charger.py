import json,re
def pages():
    for l in open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/outils/textes.jsonl'):
        yield json.loads(l)
def norm(s): return s.replace('’',"'")

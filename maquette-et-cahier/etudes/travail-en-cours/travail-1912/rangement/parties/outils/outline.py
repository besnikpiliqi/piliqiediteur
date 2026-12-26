import sys, os, re, glob
rules = sys.argv[1]
files = sorted(glob.glob(os.path.join(rules, '*.md'))) + [os.path.join(rules, 'laravel-boost/laravel-boost.md')]
for f in files:
    name = os.path.relpath(f, rules)
    lines = open(f, encoding='utf-8').read().split('\n')
    n = sum(1 for l in lines if l.strip())
    print('#### %s (%d lignes non vides)' % (name, n))
    fm = False
    for i, l in enumerate(lines, 1):
        if i == 1 and l.strip() == '---': fm = True; continue
        if fm:
            if l.strip() == '---': fm = False
            continue
        if not l.strip(): continue
        if l.startswith('#'): print('%d H %s' % (i, l[:100])); continue
        m = re.match(r'^( *)[-*] (.*)$', l)
        if m:
            d = len(m.group(1)) // 2
            if d == 0: print('%d 0 %s' % (i, m.group(2)[:115]))
            elif d == 1: print('%d   1 %s' % (i, m.group(2)[:80]))
        else:
            print('%d P %s' % (i, l[:90]))

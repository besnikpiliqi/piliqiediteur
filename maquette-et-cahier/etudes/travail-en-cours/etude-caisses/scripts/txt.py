import re, sys, html
def texte(f):
    t = open(f).read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return re.sub(r'\s+', ' ', t)
if __name__ == '__main__':
    t = texte(sys.argv[1])
    for k in sys.argv[2:]:
        for m in re.finditer(re.escape(k), t):
            print('[%s] %s' % (k, t[max(0, m.start() - 150):m.start() + 450]))
            print()

import re,sys,html as H
ASIDE=re.compile(r'<aside[^>]*class="annotation".*?</aside>',re.S)
def txt(s):
    s=re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>','',s,flags=re.S)
    s=re.sub(r'</(p|div|li|tr|h\d|section|dt|dd|label|button)>','\n',s)
    s=re.sub(r'<[^>]+>',' ',s)
    s=H.unescape(s)
    return '\n'.join(re.sub(r'\s+',' ',l).strip() for l in s.split('\n') if l.strip())

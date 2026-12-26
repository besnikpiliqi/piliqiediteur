import re, shutil, sys, os
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24f')
from liste import LISTE, EC, AVANT as _A
AV = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24f2/avant/'

PHRASE = '<p class="muted small">L’équipe donne l’accès à ce client : le propriétaire du cabinet la compose.</p>'
LI_PRINC = '<li><b>Corrigé le 21/12/2026</b> · ajoutés depuis l’écran d’origine : « DSN de décembre » et « TVA de décembre (CA3) » planifiées dans « Prochaines obligations », et la phrase sur l’équipe du dossier (equipe-du-cabinet.md l. 61).</li>'
LI_0655 = '<li><b>Corrigé le 21/12/2026</b> · ajoutée depuis l’écran d’origine : la phrase sur l’équipe du dossier (equipe-du-cabinet.md l. 61).</li>'
LI_FOND = '<li><b>Corrigé le 21/12/2026</b> · le fond reprend la fiche complétée depuis l’écran d’origine ; la fenêtre ou le menu ne change pas (equipe-du-cabinet.md l. 61).</li>'

def lignes(code):
    c = '<span class="code13">%s</span>' % code
    return ('<li><span class="edt"><b>17</b><small>janv. 2028</small></span><span class="et"><b>' + c + ' DSN de décembre</b><small>Déposée par le cabinet (le 15 tombe un samedi)</small></span><span class="ea"><span class="chip">Planifié</span></span></li>'
            '<li><span class="edt"><b>21</b><small>janv. 2028</small></span><span class="et"><b>' + c + ' TVA de décembre (CA3)</b><small>Préparée par le cabinet</small></span><span class="ea"><span class="chip">Planifié</span></span></li>')

def complete(s, kind):
    # échéances
    i = s.index('<h3>Prochaines obligations</h3>')
    j = s.index('</ul></section>', i)
    code = re.findall(r'<span class="code13">([^<]*)</span>', s[i:j])[-1]
    assert s.count('<h3>Prochaines obligations</h3>') == 1
    if code == '0427':
        s = s[:j] + lignes(code) + s[j:]
    # équipe
    k = s.index('<h3>Mission et équipe</h3>')
    t = s.index('</ul></section>', s.index('team-l', k))
    s = s[:t + 5] + PHRASE + s[t + 5:]
    # bande
    m = '<ul class="annotation__liste">'
    assert s.count(m) == 1
    s = s.replace(m, m + (LI_FOND if kind == 'fond' else (LI_PRINC if code == '0427' else LI_0655)), 1)
    return s

if __name__ == '__main__':
    for p, kind, src in LISTE:
        if kind == 'copie':
            continue
        s = open(AV + p, encoding='utf-8').read()
        n = complete(s, kind)
        open(EC + p, 'w', encoding='utf-8').write(n)
    for p, kind, src in LISTE:
        if kind == 'copie':
            shutil.copyfile(EC + src, EC + p)
    print('ok')

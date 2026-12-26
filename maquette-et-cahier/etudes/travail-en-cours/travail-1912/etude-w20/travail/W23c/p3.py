import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W23c')
from lib import *

def fenetre(fichier, classe_voile):
    w = open(T + fichier, encoding='utf-8').read()
    assert w.startswith('<div class="ov" data-a="mclose-bg">')
    w = w.replace('<div class="ov" data-a="mclose-bg">', '<div class="%s">' % classe_voile, 1)
    w = w.replace('class="mod fi-mod wx "', 'class="mod fi-mod wx"')
    w = re.sub(r'\n\s*', '', w)          # le modèle met des retours à la ligne entre les cellules
    w = w.replace('<small>Plateforme agréée</small></td><td class="chx-pcc', '</td><td class="chx-pcc')  # le modèle répète « Plateforme agréée » sous l’origine
    w = w.replace(' style=""', '')
    return w

def bande(s, lis):
    m = re.search(r'(<aside class="annotation"[^>]*>.*?<ul class="annotation__liste">)(.*?)(</ul></aside>)', s, re.S)
    assert m
    return s[:m.start()] + m.group(1) + ''.join(lis) + m.group(3) + s[m.end():]

PATCH = ('<style>.voile .fi-mod.wx{max-height:none;max-width:1040px;margin:0 auto}.voile .fi-mod.wx .mb{overflow-x:auto;overflow-y:visible;max-height:none;flex:none}@media (max-width:640px){.voile .fi-mod.wx,.voile .fi-mod.wx .mb{max-height:none!important;height:auto!important}}.voile .fi-mod.wx,.voile .fi-mod.wx .mb{height:auto!important;max-height:none!important}.chx-pc{color:var(--p700)}.fi-btn:not(.gray):not(.success):not(.danger){background:var(--p700)}.fi-badge.primary{color:var(--p700)}'
         'button.piliqi-charges__rien--ajout.piliqi-charges__rien{color:var(--g600)}'
         '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .chx-pc{color:var(--p300)}:root:not([data-theme="light"]) button.piliqi-charges__rien--ajout.piliqi-charges__rien{color:var(--g300)}:root:not([data-theme="light"]) .fi-badge.primary{color:var(--p300)}:root:not([data-theme="light"]) .chx-bad,:root:not([data-theme="light"]) .chx-bad *{color:var(--da400,#f87171)!important}'
         ':root:not([data-theme="light"]) .piliqi-charges__legende,:root:not([data-theme="light"]) .piliqi-charges__legende>span{color:var(--g300)}}:root[data-theme="dark"] .chx-pc{color:var(--p300)}:root[data-theme="dark"] button.piliqi-charges__rien--ajout.piliqi-charges__rien{color:var(--g300)}</style>')

NOUVEAU = '<li><b class="marque marque--nouveau">Nouvel écran</b> · %s : %s (%s).</li>'

# ============ fenêtre sur la page de la collaboratrice (R14.2)
fond = open(EC + 'images-module-14/R14.2-charges-collaboratrice.html', encoding='utf-8').read()
s = sub(fond, '<title>Charges · collaboratrice comptable</title>', '<title>Charges d’une case · PILIQI</title>')
w = fenetre('modele-fenetre-case-transport.html', 'voile voile--centre')
w = sub(w, 'data-id="pc21"', 'data-id="pc21"', 5) if False else w
fin = '</div></body></html>'
assert s.endswith(fin) or s.rstrip().endswith(fin), s[-60:]
k = s.rindex('</div></body>')
s = s[:k] + w + s[k:]
lis = [
 NOUVEAU % ('Charges d’une case', 'un clic sur la case « Transport de marchandises · novembre » ouvre ses charges en fenêtre : titre, nombre de charges, pastilles par état, une ligne par charge avec ses montants et les gestes de la collaboratrice comptable, puis « Ajouter une charge » et « Fermer »', 'charges-et-tva.md l. 25'),
 '<li><b>Ajout</b> · la ligne « À valider » porte « Valider », « Écrire les chiffres », « Renvoyer au client » et « Supprimer » : le collaborateur comptable saisit et valide, et renvoie au client avec un mot obligatoire (charges-et-tva.md l. 20 et l. 45) ; une charge validée ne porterait que « Corriger », avec un motif (charges-et-tva.md l. 46).</li>',
 '<li><b>Ajout</b> · « Pièce » : le fichier de la charge s’ouvre depuis la ligne, la pièce étant obligatoire pour valider (charges-et-tva.md l. 29).</li>',
 '<li><b>Ajout</b> · « Ajouter une charge » dans la fenêtre dépose une charge de ce type, au mois de la case (charges-et-tva.md l. 25).</li>',
]
s = bande(s, lis)
s = sub(s, '</head>', PATCH + '</head>')
open(EC + 'images-module-14/R14.2-fenetre-charges-d-une-case.html', 'w', encoding='utf-8').write(s)

# ============ fenêtre sur la page de la société (E10.1)
fond = open(EC + 'images-module-10/E10.1-charges-entete-et-tva-du-mois.html', encoding='utf-8').read()
s = sub(fond, '<title>Charges</title>', '<title>Charges d’une case · PILIQI</title>')
s = s.replace(' class="ajout ajout--sans-marge" data-etiquette="Ajout"', '')
assert 'data-etiquette' not in s[s.index('<body'):]
w = fenetre('modele-fenetre-case-societe.html', 'voile voile--centre')
k = s.rindex('</div></body>')
s = s[:k] + w + s[k:]
lis = [
 NOUVEAU % ('Charges d’une case', 'un clic sur la case « Loyer · novembre » ouvre ses trois charges, une par établissement, en fenêtre : titre, nombre de charges, pastilles par état, une ligne par charge avec ses montants, le total, puis « Ajouter une charge » et « Fermer »', 'charges-et-tva.md l. 25'),
 '<li><b>Ajout</b> · aucune ligne ne porte de geste de validation ni de correction : le cabinet de la société valide ses charges, le propriétaire ne valide que tant qu’aucun comptable ne le fait (charges-et-tva.md l. 17 et l. 46).</li>',
 '<li><b>Ajout</b> · la colonne « Établissement » dit pour chaque charge l’établissement qu’elle désigne, ou « Toute la société » (charges-et-tva.md l. 25).</li>',
 '<li><b>Ajout</b> · « Ajouter une charge » dans la fenêtre dépose une charge de ce type, au mois de la case (charges-et-tva.md l. 25).</li>',
]
s = bande(s, lis)
s = sub(s, '</head>', PATCH + '</head>')
open(EC + 'images-module-10/N10.1-fenetre-charges-d-une-case.html', 'w', encoding='utf-8').write(s)
print('ok')

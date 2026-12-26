import re, sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24o')
from lib import *

ICO = '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
P_DL = 'M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3'
P_ARCH = 'm20.25 7.5-.625 10.632a2.25 2.25 0 0 1-2.247 2.118H6.622a2.25 2.25 0 0 1-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125Z'
P_LOCK = 'M16.5 10.5V6.75a4.5 4.5 0 1 0-9 0v3.75m-.75 11.25h10.5a2.25 2.25 0 0 0 2.25-2.25v-6.75a2.25 2.25 0 0 0-2.25-2.25H6.75a2.25 2.25 0 0 0-2.25 2.25v6.75a2.25 2.25 0 0 0 2.25 2.25Z'
def ico(p, n=18): return ICO % (n, n, p)

MODELE = rd(T + 'modele-telecharger.html')
LIGNES = re.findall(r'<tr><td><input type="checkbox" data-c="dlsel" value="([^"]*)" aria-label="([^"]*)"></td>(.*?)</tr>', MODELE, re.S)
assert len(LIGNES) == 25
TTC = re.findall(r'<td class="r">([^<]*)</td>', MODELE)
assert len(TTC) == 25
SEL = 3
TOTAL_SEL = '1\u202f343,32 €'   # 585,49 + 464,01 + 293,82

STYLE = ('<style id="w24o">'
 '.dl24 .pg-on{background:var(--m1-accent-fond);color:var(--m1-accent-texte);box-shadow:inset 0 0 0 1.5px var(--m1-accent-trait)}'
 '.dl24 .pg-on:hover{background:var(--m1-accent-fond)}'
 '.dl24 .fi-chk small.blk{margin-top:0}'
 '.dl24 .msg14{margin:20px 0 0}'
 '.dl24 .msg14 .pg-per{margin-top:6px}'
 '.dl24 .msg14 .pg-btns{align-self:end}'
 '.dl24 .pg-t th,.dl24 .pg-t td{padding:9px 8px}'
 '.dl24 .pg-t td:first-child,.dl24 .pg-t th:first-child{padding-left:10px;width:34px}'
 '.dl24 .pg-t .fi-badge{margin-top:3px}'
 '.dl24 .pg-tw{margin:0}'
 '.dl24 fieldset[disabled]{opacity:.6}'
 '.dl24 .vide24{display:grid;gap:4px;padding:14px 16px;margin-top:14px;border-radius:12px;background:var(--m1-fond-doux);box-shadow:inset 0 0 0 1px var(--ring);font-size:14px;line-height:20px}'
 '.dl24 .vide24 b{font-size:15px}.dl24 .vide24 span{color:var(--tx2)}'
 '.dl24 .menu-liste14{margin-top:10px}'
 '.dl24 .pg-t .gestes13 .bouton{white-space:nowrap}'
 '.dl24 .pg-t.tl24 th:first-child,.dl24 .pg-t.tl24 td:first-child{width:44%;padding-left:8px}'
 '.dl24 .pg-t.tl24 td.r{white-space:normal}'
 '@media (max-width:640px){.dl24 .pg-t{min-width:560px}.dl24 .fi-sec>.sb{padding:16px}.dl24 .fi-sec>.sh2{padding:14px 16px}}'
 '</style>')

def avec_style(s):
    assert s.count('</head>') == 1
    return s.replace('</head>', STYLE + '</head>', 1)

def sec(titre, corps, acts='', icone=None, extra=''):
    h3 = (ico(P_DL, 20) if icone else '') + titre
    a = '<div class="acts">%s</div>' % acts if acts else ''
    return '<section class="fi-sec %s"><div class="sh2"><div class="tt"><h3>%s</h3></div>%s</div><div class="sb">%s</div></section>' % (extra, h3, a, corps)

def chk(label, on, name=None, kind='checkbox', small='', dis=False, val=''):
    nm = ' name="%s"' % name if name else ''
    sm = '<small class="blk">%s</small>' % small if small else ''
    return '<label class="fi-chk n"><input type="%s"%s%s%s%s><span>%s%s</span></label>' % (kind, nm, ' checked' if on else '', ' disabled' if dis else '', (' value="%s"' % val) if val else '', label, sm)

def bouton_prep(): return '<a class="bouton bouton--principal" href="#">%sPréparer le téléchargement</a>' % ico(P_ARCH)
def bouton_refuse(): return '<span class="geste-refuse13">%sPréparer le téléchargement</span>' % ico(P_LOCK, 20)

MEMBRE = [('0641', 'Mobile Express', 'Signataire'), ('0427', 'Atelier Morel', 'Chef de mission'), ('0512', 'Hôtel des Tilleuls', 'Chef de mission'),
          ('0633', 'Lebrun Mobile', 'Chef de mission'), ('0655', 'Troc Multimédia', 'Chef de mission'), ('0702', 'Maison Ferrand', 'Chef de mission')]

def carte_client(ouvert=False, vide=False):
    if vide:
        sel = '<span class="fi-in dis"><select id="client-des-documents" disabled><option selected>Aucun dossier</option></select></span>'
        bloc = ('<div class="vide24"><b>Aucun de vos dossiers n’ouvre ce téléchargement</b><span>Votre rôle dans vos dossiers ne prépare pas de ZIP de documents. Adressez-vous au propriétaire du cabinet.</span></div>')
        return '<section class="fi-sec nohd"><div class="sb"><div class="pg-row pg-client-dl"><label for="client-des-documents" class="pg-b">Client</label>%s</div>%s</div></section>' % (sel, bloc)
    sel = '<span class="fi-in"><select id="client-des-documents"><option selected>Mobile Express (SIREN 005 569 900)</option></select></span>'
    liste = ''
    if ouvert:
        liste = ('<div class="menu-liste14" role="listbox" aria-label="Clients"><span class="petit13" style="padding:6px 10px">Seulement les dossiers où votre rôle prépare des téléchargements</span>'
                 + ''.join('<div class="ni" style="padding:8px 12px"><span class="code13">%s</span> %s <small class="petit13">· %s</small></div>' % c for c in MEMBRE) + '</div>')
    return '<section class="fi-sec nohd"><div class="sb"><div class="pg-row pg-client-dl"><label for="client-des-documents" class="pg-b">Client</label>%s</div>%s</div></section>' % (sel, liste)

PERIODES = [('Ce mois', 0), ('Mois dernier', 0), ('Trimestre en cours', 0), ('Trimestre dernier', 0), ('Exercice en cours', 1), ('Exercice précédent', 0)]

def carte_periode(stock, vide=False):
    d = ' disabled' if vide else ''
    dv = lambda v: '' if vide else v
    h = ('<div class="pg-per"><label><span>Du</span><span class="fi-in%s"><input type="text" value="%s"%s></span></label><label><span>Au</span><span class="fi-in%s"><input type="text" value="%s"%s></span></label></div>'
         % (' dis' if vide else '', dv('01/01/2027'), d, ' dis' if vide else '', dv('03/12/2027'), d))
    h += '<div class="pg-btns pg-mt">' + ''.join('<button type="button" class="fi-btn gray sm%s"%s%s>%s</button>' % (' pg-on' if on and not vide else '', ' aria-pressed="true"' if on and not vide else '', d, l) for l, on in PERIODES) + '</div>'
    h += '<p class="pg-gris pg-mt">Les jours sont ceux du calendrier de chaque établissement : le jour d’émission d’une vente ou d’un avoir, la date de la facture du fournisseur d’un achat, la journée d’une clôture, le jour d’enregistrement d’un paiement. Les charges se choisissent par leur mois de TVA : celles des mois que la période touche, même en partie.</p>'
    on = (lambda x: x and not vide)
    types = [('Ventes (factures et tickets)', 1, ''), ('Avoirs des clients', 1, ''), ('Factures d’achat', 1, 'avec bons de rachat et contrats de dépôt, lus avec la pièce'),
             ('Avoirs fournisseur', 1, ''), ('Clôtures du jour (tickets Z)', 0, ''), ('Relevé des encaissements', 0, ''), ('Charges (pièces)', 1, 'celles des mois que la période touche')]
    h += '<fieldset class="pg-fs"%s><legend>Types de documents</legend><div class="pg-cols2">%s</div></fieldset>' % (d, ''.join(chk(l, on(c), small=sm, dis=vide) for l, c, sm in types))
    if stock and not vide:
        h += ('<div class="msg14"><b>État du stock à une date</b><span>La valeur du stock des objets d’occasion et des produits suivis, à la date choisie, par établissement.</span>'
              '<div class="pg-per"><label><span>À la date du</span><span class="fi-in"><input type="text" value="03/12/2027"></span><small>Un jour, jamais dans le futur.</small></label>'
              '<div class="pg-btns"><span style="font-weight:500;font-size:14px;margin-right:2px">Origine</span><button type="button" class="fi-btn gray sm pg-on" aria-pressed="true">Toutes</button><button type="button" class="fi-btn gray sm">Rachat</button><button type="button" class="fi-btn gray sm">Dépôt-vente</button></div></div>'
              '<small>Sans nom de vendeur ni de déposant : le nom ne se lit qu’avec sa pièce, dans « Ventes et achats ».</small></div>')
    h += ('<fieldset class="pg-fs"%s><legend>Origine des factures d’achat et des avoirs fournisseurs</legend><div class="pg-row">%s%s%s</div>%s</fieldset>'
          % (d, chk('Toutes', on(1), 'dlorig', 'radio', dis=vide), chk('Saisie manuelle', 0, 'dlorig', 'radio', dis=vide), chk('Reçues automatiquement', 0, 'dlorig', 'radio', dis=vide),
             chk('Seulement ceux dont la pièce du fournisseur manque', 0, dis=vide).replace('class="fi-chk n"', 'class="fi-chk n pg-mt"')))
    h += ('<fieldset class="pg-fs"%s><legend>Charges</legend><div class="pg-row">%s%s</div></fieldset>'
          % (d, chk('Seulement les charges validées', on(1), 'dlchst', 'radio', dis=vide), chk('Toutes les charges, quel que soit leur état', 0, 'dlchst', 'radio', dis=vide)))
    if vide:
        h += '<fieldset class="pg-fs"%s><legend>Établissements</legend><p class="pg-gris">—</p></fieldset>' % d
    else:
        h += ('<fieldset class="pg-fs"><legend>Établissements</legend><div class="pg-cols2">%s%s%s%s</div></fieldset>'
              % (chk('Toute la société (charges sans établissement)', 1), chk('Paris 11e · Oberkampf (PAR)', 1), chk('Montreuil · Croix-de-Chavaux (MTR)', 1), chk('Vincennes · Château (VIN)', 1)))
    return sec('Période et documents', h, icone=True)

def carte_trouves(vide=False):
    if vide:
        corps = '<p>Aucun document pour cette recherche.</p><p class="pg-mt"><b>Sélection : 0 document, 0,00 € TTC</b></p>'
        acts = '<button type="button" class="fi-btn gray sm" disabled>Tout sélectionner</button><button type="button" class="fi-btn gray sm" disabled>Tout désélectionner</button>'
        return sec('Documents trouvés : 0', corps, acts)
    rows = ''
    for k, ((val, aria, reste), ttc) in enumerate(zip(LIGNES, TTC)):
        rows += '<tr><td><input type="checkbox" value="%s" aria-label="%s"%s></td>%s</tr>' % (val, aria, ' checked' if k < SEL else '', reste)
    tab = ('<div class="pg-tw defile"><table class="pg-t"><thead><tr><th><span class="sr">Choisir</span></th><th>Type</th><th>Établissement</th><th>Numéro</th><th>Date</th><th>Tiers</th><th class="r">TTC</th></tr></thead><tbody>%s</tbody></table></div>' % rows)
    pied = ('<div class="pg-btns pg-mt"><button type="button" class="fi-btn gray sm" disabled>Page précédente</button><span class="pg-gris">Page 1 sur 60</span><button type="button" class="fi-btn gray sm">Page suivante</button></div>'
            '<p class="pg-mt" data-selection=""><b>Sélection : %d documents, %s TTC</b></p>' % (SEL, TOTAL_SEL))
    acts = '<button type="button" class="fi-btn gray sm">Tout sélectionner</button><button type="button" class="fi-btn gray sm">Tout désélectionner</button>'
    return sec('Documents trouvés : 1 482', tab + pied, acts)

def carte_format(vide=False):
    d = ' disabled' if vide else ''
    h = '<div class="pg-row">%s%s%s</div>' % (chk('PDF (ZIP)', not vide, 'dlfmt', 'radio', dis=vide), chk('Récapitulatif (CSV)', 0, 'dlfmt', 'radio', dis=vide), bouton_refuse() if vide else bouton_prep())
    h += '<p class="pg-gris pg-mt">Le fichier se prépare en arrière-plan : une notification vous prévient quand il est prêt, et son lien vaut sept jours, pour vous seul.</p>'
    h += '<p class="pg-gris pg-mt">Dans le récapitulatif (CSV), une charge sans pièce est dite « Manquante » ; les pièces des charges vont, telles qu’enregistrées, dans le dossier « Charges » du ZIP.</p>'
    return sec('Format et téléchargement', h)

def carte_telechargements_vide():
    return sec('Vos téléchargements des sept derniers jours', '<p>Aucun téléchargement.</p>')

def contenu(stock=True, ouvert=False, vide=False):
    cartes = carte_client(ouvert, vide) + carte_periode(stock, vide) + carte_trouves(vide) + carte_format(vide) + carte_telechargements_vide()
    return '<div class="fi-stack dl24">%s</div>' % cartes

def bande(s, premiere, remplacements=()):
    m = ASIDE.search(s); a = m.group(0)
    marque = '<ul class="annotation__liste">'
    assert a.count(marque) == 1
    a2 = a.replace(marque, marque + premiere, 1)
    for old, new in remplacements:
        a2 = sub(a2, old, new)
    return s[:m.start()] + a2 + s[m.end():]

LIGNE_PRINC = '<li><b>Corrigé le 21/12/2026</b> · disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19).</li>'

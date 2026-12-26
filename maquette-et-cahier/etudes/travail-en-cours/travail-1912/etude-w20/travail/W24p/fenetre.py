import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24p')
from lib import *
P = 'images-module-13/R13.3-nouveau-dossier.html'
s = rd(AVANT + P)           # toujours depuis la copie « avant »
k = s.index('<div class="voile voile--centre">')
fin = '</div></body></html>'
assert s.rstrip().endswith(fin)
corps_fin = len(s.rstrip()) - len(fin)
old = s[k:corps_fin]
assert old.endswith('</section></div>')
svgs = re.findall(r'<svg.*?</svg>', old, re.S)
ICO_PLUS, ICO_X, ICO_BAS, ICO_OK = svgs
def svg(n, d, w=14):
    return '<svg class="i" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % (w, w, d)
REFRESH = svg(0, '<path d="M20 11a8 8 0 1 0-2.3 5.7"></path><path d="M20 4.5V11h-6.5"></path>')
CAL = svg(0, '<rect x="3.5" y="5" width="17" height="15.5" rx="2"></rect><path d="M3.5 10h17M8 3v4M16 3v4"></path>')
SHIELD = svg(0, '<path d="M12 3 4.5 6v5.5c0 4.5 3.2 8.2 7.5 9.5 4.3-1.3 7.5-5 7.5-9.5V6z"></path><path d="m8.5 12 2.5 2.5 4.5-5"></path>')
def sel(txt, cid=None):
    return '<span class="select13"><span>%s</span>%s</span>' % (txt, ICO_BAS)
def champ(lib, valeur='', aide=None, cid=None, ph=None, large=False):
    i = ' id="%s"' % cid if cid else ''
    f = ' for="%s"' % cid if cid else ''
    p = ' placeholder="%s"' % ph if ph else ''
    a = '<p class="champ__aide">%s</p>' % aide if aide else ''
    c = ' champ--large' if large else ''
    return '<div class="champ%s"><label class="champ__libelle"%s>%s</label><input class="champ__saisie"%s type="text" value="%s"%s>%s</div>' % (c, f, lib, i, valeur, p, a)
def champsel(lib, txt, aide=None, large=False):
    a = '<p class="champ__aide">%s</p>' % aide if aide else ''
    c = ' champ--large' if large else ''
    return '<div class="champ%s"><span class="champ__libelle">%s</span>%s%s</div>' % (c, lib, sel(txt), a)
def ck(txt, on):
    return '<label class="ck"><input type="checkbox"%s> %s</label>' % (' checked' if on else '', txt)

c1 = ('<section class="carte"><div class="nsec nsec--carte"><b>1</b> La société</div>'
  '<div class="fg2">'
  + champ('SIREN du client', '', 'Neuf chiffres, sans espace. Le cabinet ne lit aucune société déjà inscrite sur PILIQI : la création ne dit jamais si le SIREN y est.', 'n-siren')
  + champ('Dénomination', '', 'Telle que le client la fait figurer sur ses documents.', 'n-nom')
  + champ('Forme juridique', '', None, 'n-forme')
  + champ('Activité (code NAF)', '', None, 'n-naf')
  + champ('Siège', '', None, 'n-siege')
  + champ('Date de création', '22/11/2027', None, 'n-cre')
  + champ('Dirigeant', '', None, 'n-dir', 'Initiale et nom')
  + champ('Qualité', '', None, 'n-qual', 'président, gérant…')
  + '</div>'
  '<p class="sous-n">Le type de dossier</p>'
  + champsel('Type', 'Société commerciale à l’IS · SAS, SASU, SARL, EURL, SELARL…')
  + '<div class="fg2">'
  + champ('Chiffre d’affaires ou recettes annuels (€)', '120 000', None, 'n-ca')
  + champ('Salariés', '0', None, 'n-eff')
  + champsel('TVA', 'Automatique selon le chiffre d’affaires')
  + champsel('Paie', 'Aucun salarié')
  + champsel('Origine du dossier', 'Création d’entreprise')
  + champsel('Établissement du cabinet où le dossier se facture', 'Cabinet Exemple · Lyon 2e (siège)', 'Le propriétaire le choisit ; il se change plus tard.', True)
  + '</div></section>')
c2 = ('<section class="carte"><div class="nsec nsec--carte"><b>2</b> La mission</div>'
  '<div class="ckl">'
  + ck('Tenue de la comptabilité', 1) + ck('Présentation des comptes annuels', 1) + ck('Déclarations fiscales (TVA, liasse, CFE)', 1)
  + ck('Paie et DSN', 0) + ck('Juridique annuel (approbation des comptes)', 1) + ck('Conseil et prévisionnel', 0)
  + '</div><div class="fg2">'
  + champsel('Chef de mission', 'Paul R.') + champsel('Comptable au quotidien', 'Inès B.')
  + '</div></section>')
def e(d, t, p):
    return '<li><span class="obd">%s</span><span><b>%s</b><small class="blk muted">%s</small></span></li>' % (d, t, p)
panneau = ('<aside class="ncr" id="ncprev"><div class="nsec"><b>' + REFRESH + '</b> Ce que PILIQI paramètre seul</div>'
  '<ul class="kv sm">'
  '<li><span>Imposition</span><span>Impôt sur les sociétés · BIC</span></li>'
  '<li><span>TVA</span><span>CA3 trimestrielle <small class="muted">(jusqu’à 1 M€ : trimestrielle)</small></span></li>'
  '<li><span>Exercice</span><span>22/11/2027 – 31/12/2028 (premier exercice)</span></li>'
  '<li><span>Plan comptable</span><span>Plan comptable général (règlement ANC 2014-03 modifié, dont le règlement ANC 2022-06)</span></li>'
  '<li><span>Journaux</span><span>Achats, Ventes, Banque, Opérations diverses</span></li>'
  '<li><span>Déclaration annuelle</span><span>Liasse 2065 et annexes</span></li></ul>'
  '<div class="nsec"><b>' + CAL + '</b> Échéancier généré</div><ul class="obl">'
  + e('31/12/2027', 'Déclaration initiale de CFE (1447-C)', 'Année de création : pas de CFE à payer en 2027')
  + e('19/01/2028', 'TVA du 4e trimestre 2027 (CA3)', 'Puis chaque trimestre · télétransmise après l’accord du client')
  + e('15/03/2028', 'Pas d’acompte d’impôt sur les sociétés', 'Les acomptes commencent après le premier exercice')
  + e('03/05/2029', 'Première liasse fiscale', 'Premier exercice clos le 31/12/2028')
  + '</ul><p class="muted small note-pan">' + SHIELD + ' Règles 2027.4 du 01/12/2027 · 4&nbsp;missions cochées.</p>'
  '<p class="muted small note-pan">Les honoraires se fixent dans la lettre de mission du dossier, jamais ici.</p></aside>')
new = ('<div class="voile voile--centre"><section class="fenetre fenetre--dossier" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
  '<div class="fenetre__tete"><span class="fenetre__icone">' + ICO_PLUS + '</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Nouveau dossier</h2>'
  '<p class="fenetre__sous-titre">Cabinet Exemple · SIREN <span class="nombre-fixe">009 900 119</span></p></div>'
  '<button type="button" class="bouton-fermer" aria-label="Fermer">' + ICO_X + '</button></div>'
  '<div class="dossier-corps"><div class="ncgrid"><div class="ncl">' + c1 + c2 + '</div>' + panneau + '</div></div>'
  '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">' + ICO_OK + 'Créer le dossier</a></div>'
  '</section></div>')
CSS = ('<style id="w24p">'
  '.fenetre--dossier{width:min(960px,100%);gap:0;padding:0;overflow:hidden;background:var(--bg)}'
  '.fenetre--dossier .fenetre__tete{padding:20px 24px;background:var(--sf);border-bottom:1px solid var(--m1-trait)}'
  '.fenetre--dossier .fenetre__pied{padding:16px 24px;background:var(--sf);border-top:1px solid var(--m1-trait)}'
  '.dossier-corps{padding:20px 24px 24px}'
  '.fenetre--dossier .ncgrid{align-items:start}'
  '.fenetre--dossier .ncl{gap:16px}'
  '.fenetre--dossier .carte{gap:14px;padding:18px 20px}'
  '.fenetre--dossier .nsec{font-size:14.5px;margin:0}'
  '.fenetre--dossier .nsec b{min-width:24px;height:24px}'
  '.fenetre--dossier .nsec--carte{font-size:16px}'
  '.fenetre--dossier .fg2{gap:14px}'
  '.fenetre--dossier .fg2 > .champ{align-content:start}'
  '.fenetre--dossier .sous-n{margin:2px 0 -4px;font-size:13px;font-weight:650;color:var(--tx2);text-transform:none}'
  '.fenetre--dossier .select13{width:100%;justify-content:space-between;min-width:0;height:auto;min-height:40px;padding-top:6px;padding-bottom:6px}'
  '.fenetre--dossier .select13 > span{min-width:0;white-space:normal;line-height:19px}'
  '.fenetre--dossier .ncr{background:var(--sf);box-shadow:var(--m1-ombre);border-radius:16px;padding:18px 20px;display:grid;gap:10px;position:sticky;top:0}'
  '.fenetre--dossier .ncr .nsec b svg{display:block}'
  '.fenetre--dossier .ncr .obl li{grid-template-columns:84px minmax(0,1fr)}'
  '.fenetre--dossier .ncr .obd{font-size:12.5px}'
  '.fenetre--dossier .note-pan{display:flex;gap:6px;align-items:flex-start;margin:0}'
  '.fenetre--dossier .note-pan svg{flex:none;margin-top:2px}'
  '@container fenetre (max-width:760px){'
  '.fenetre--dossier .ncgrid{grid-template-columns:minmax(0,1fr)}'
  '.fenetre--dossier .ncr{position:static}'
  '.fenetre--dossier .fg2{grid-template-columns:minmax(0,1fr)}'
  '.fenetre--dossier .fenetre__tete,.fenetre--dossier .fenetre__pied{padding-left:16px;padding-right:16px}'
  '.fenetre--dossier .dossier-corps{padding:16px}'
  '.fenetre--dossier .carte{padding:16px}'
  '.fenetre--dossier .fenetre__pied .bouton{flex:1 1 0}}'
  '</style>')
out = s[:k] + new + s[corps_fin:]
out = sub(out, '</head>', CSS + '</head>')
out = ajoute_ligne(out)
out = sub(out, '<li><b class="marque">Modernisé</b> · fenêtre « Nouveau dossier » (« Nouveau client » de 213), au propriétaire seul.</li>',
  '<li><b class="marque">Modernisé</b> · fenêtre « Nouveau dossier » (« Nouveau client » de 213), au propriétaire seul : deux étapes (la société, la mission), les champs du modèle et le panneau « Ce que PILIQI paramètre seul » à droite ; sans honoraires, qui viennent de la lettre de mission du dossier (production-comptable-du-cabinet.md l. 28).</li>')
out = sub(out, 'SIREN et dénomination sont saisis à la main : le cabinet ne lit aucune société inscrite et rien ne dit si le SIREN l’est déjà (isolation-et-lectures.md).',
  'le cabinet saisit à la main le SIREN, la dénomination et le reste de la société : aucune recherche parmi les sociétés inscrites, ni dans un annuaire, et rien ne dit si le SIREN l’est déjà ; ni l’origine « La société tient déjà sa gestion dans PILIQI », ni l’invitation à la création (isolation-et-lectures.md l. 83 ; equipe-du-cabinet.md l. 60).')
wr(EC + P, out)
print('ok', len(out))

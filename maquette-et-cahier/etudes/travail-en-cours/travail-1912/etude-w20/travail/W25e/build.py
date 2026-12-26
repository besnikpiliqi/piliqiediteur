import sys, re
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W25e')
from lib import *
ONLY = set(sys.argv[1:])
_ecrire = ecrire


def ecrire(p, s):
    if ONLY and p.split('/')[-1][:-5] not in ONLY:
        return
    _ecrire(p, s)


CSS_MARQUE = '.marque{display:inline-block;padding:0 9px;border-radius:999px;box-shadow:inset 0 0 0 1.5px currentColor;white-space:nowrap}'
CSS_MARQUE_N = '.marque--nouveau{color:var(--m1-accent-texte)}'
CSS_ENTETE = '.who-t small{max-width:none}.fi-ten b{white-space:normal;overflow:visible;text-overflow:clip}'
CSS_OK = '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}'
CSS_ANNOT = (
    '.annotation{margin:0;padding:12px 24px 14px;box-sizing:border-box;background:#EFF6FF;color:#1D4ED8;box-shadow:inset 0 -2px 0 0 #3B82F6;font:13.5px/20px Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}\n'
    '.annotation__titre{display:flex;align-items:center;gap:8px;margin:0 0 4px;font-size:12px;line-height:16px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}\n'
    '.annotation__liste{display:grid;gap:3px;margin:0;padding:0 0 0 18px}\n'
    '.annotation__liste li{margin:0}\n'
    '.annotation b{font-weight:700}\n'
    '@media (max-width:640px){.annotation{padding:12px 16px 14px}}\n'
    '@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .annotation{background:rgba(59,130,246,.16);color:#93C5FD;box-shadow:inset 0 -2px 0 0 #60A5FA}}\n'
    ':root[data-theme="dark"] .annotation{background:rgba(59,130,246,.16);color:#93C5FD;box-shadow:inset 0 -2px 0 0 #60A5FA}'
)


def rep(s, old, new, n=1):
    assert s.count(old) == n, (s.count(old), old[:90])
    return s.replace(old, new)


def titre(s, t):
    return re.sub(r'<title>.*?</title>', '<title>%s · PILIQI</title>' % t, s, count=1, flags=re.S)


def bande(s, lis):
    ul = '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % l for l in lis) + '</ul>'
    assert s.count('<ul class="annotation__liste">') == 1
    s = s.replace('<aside aria-label="Annotation de maquette" class="annotation">', '<aside class="annotation" aria-label="Annotation de maquette">')
    return re.sub(r'<ul class="annotation__liste">.*?</ul>', lambda m: ul, s, count=1, flags=re.S)


def nouveau(t):
    return '<b class="marque marque--nouveau">Nouvel écran</b> · ' + t


def css_si_absent(s, avec_annotation=False):
    add = ''
    if not a_regle(s, r'^\.marque$'): add += CSS_MARQUE + '\n'
    if not a_regle(s, r'^\.marque--nouveau$'): add += CSS_MARQUE_N + '\n'
    if not a_regle(s, r'^\.alerte--ok$'): add += CSS_OK + '\n'
    if avec_annotation and not a_regle(s, r'^\.annotation$'): add += CSS_ANNOT + '\n'
    add += CSS_ENTETE + '\n'
    if add:
        s = rep(s, '</head>', '<style>' + add + '</style></head>')
    return s


def sans_fenetre(s):
    i = s.find('<div class="voile voile--centre">')
    assert i > 0
    k = s.find('</section></div>', i) + len('</section></div>')
    return s[:i] + s[k:]


def ok_bandeau(texte, svg_ok, marge=False):
    st = ' style="margin-bottom:16px"' if marge else ''
    return '<div class="alerte alerte--ok" role="status"%s>%s<div class="alerte__texte"><p>%s</p></div></div>' % (st, svg_ok, texte)


# ------------------------------------------------------------------ icônes (recopiées de la maquette)
mdl = lire('images-module-2/N2-fenetre-changer-mot-passe-expert-comptable-decla.html')
ico_cadenas22 = svg_avant(mdl, '</span><div class="fenetre__titres">')
ico_fermer = svg_avant(mdl, '</button></div><div class="champ champ--large"><label class="champ__libelle" for="actuel">')
ico_cadenas16 = svg_avant(mdl, 'Mot de passe actuel</label>')
ico_oeil = re.search(r'<button type="button" class="champ__oeil".*?</button>', mdl, re.S).group(0)
ico_info = re.search(r'<div class="alerte alerte--info".*?(<svg.*?</svg>)', mdl, re.S).group(1)
apres_mdp = lire('images-module-2/N2-fenetre-changer-mot-passe-expert-comptable-decla-apres.html')
ico_ok = re.search(r'<div class="alerte alerte--ok".*?(<svg.*?</svg>)', apres_mdp, re.S).group(1)
CHECK18 = '<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'


def fenetre_mdp(icone, sous_titre, recap, aide, bouton):
    """fenêtre « Confirmer avec votre mot de passe » (forme de la fenêtre du mot de passe du profil)"""
    return (
        '<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
        '<div class="fenetre__tete"><span class="fenetre__icone">%s</span><div class="fenetre__titres">'
        '<h2 class="fenetre__titre" id="titre-fenetre">Confirmer avec votre mot de passe</h2>'
        '<p class="fenetre__sous-titre">%s</p></div>'
        '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
        '<ul class="liste-donnees">%s</ul>'
        '<div class="champ champ--large"><label class="champ__libelle" for="actuel">%sMot de passe actuel</label>'
        '<div class="champ__rangee"><input class="champ__saisie" id="actuel" name="actuel" type="password" value="••••••••">%s</div></div>'
        '<div class="alerte alerte--info" role="status">%s<div class="alerte__texte"><p>%s</p></div></div>'
        '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a>'
        '<a class="bouton bouton--principal" href="#">%s%s</a></div></section></div>'
    ) % (icone, sous_titre, ico_fermer, recap, ico_cadenas16, ico_oeil, ico_info, aide, CHECK18, bouton)


def poser_fenetre(s, fen):
    return rep(s, '</main></div></div></body>', '</main></div>' + fen + '</div></body>')


# ================================================================== 1 et 2 : profil de N. Roux
D109 = 'images-module-10/N10.9-mes-vehicules.html'
d109 = lire(D109)
ico_nom = svg_avant(d109, 'Votre nom</h2>').replace('width="20" height="20"', 'width="22" height="22"')
ico_mail = svg_avant(d109, 'Adresse e-mail de contact (facultative)</h2>').replace('width="20" height="20"', 'width="22" height="22"')
NOUVEAU_NOM = 'Nadia Roux'
NOUVELLE_ADRESSE = 'n.roux@exemple.fr'
COMPTE = 'N. Roux, vendeur de l’établissement Montreuil · Croix-de-Chavaux'
RN = 'connexion-et-securite.md'

# --- 1 fenêtre
s = titre(d109, 'Changer le nom')
s = css_si_absent(s)
s = poser_fenetre(s, fenetre_mdp(
    ico_nom, 'Changer votre nom',
    '<li><span>Nom actuel</span><b>N. Roux</b></li><li><span>Nouveau nom</span><b>%s</b></li>' % NOUVEAU_NOM,
    'Un changement de nom ne réécrit aucun document déjà émis.', 'Confirmer'))
s = bande(s, [
    nouveau('Changer le nom, fenêtre « Confirmer avec votre mot de passe » : le nouveau nom écrit, le mot de passe actuel demandé dans la fenêtre (%s l. 53).' % RN),
    '<b>Ajout</b> · le vendeur change lui-même son nom en donnant son mot de passe actuel ; aucun lien de confirmation (%s l. 53).' % RN,
    '<b>Ajout</b> · « Un changement de nom ne réécrit aucun document déjà émis. » (%s l. 53 ; texte de la carte « Votre nom »).' % RN,
    '<b>Données fixes</b> · « Nadia Roux » est le nom d’exemple écrit dans la fenêtre ; le fond est la page de départ telle qu’elle est.',
])
ecrire('images-module-10/N10.9-fenetre-changer-le-nom.html', s)

# --- 1 après
a = d109
a = titre(a, 'Nom changé')
a = css_si_absent(a)
a = rep(a, 'title="N. Roux · Vendeur de l’établissement Montreuil · Croix-de-Chavaux">NR</span>', 'title="%s · Vendeur de l’établissement Montreuil · Croix-de-Chavaux">NR</span>' % NOUVEAU_NOM)
a = rep(a, '<b>N. Roux</b><small>Vendeur de l’établissement', '<b>%s</b><small>Vendeur de l’établissement' % NOUVEAU_NOM)
a = rep(a, '<p class="identite-profil__nom">N. Roux</p>', '<p class="identite-profil__nom">%s</p>' % NOUVEAU_NOM)
a = rep(a, 'name="nom" type="text" value="N. Roux"', 'name="nom" type="text" value="%s"' % NOUVEAU_NOM)
a = rep(a, '<div class="page-m1">', '<div class="page-m1">' + ok_bandeau('Votre nom est changé. Un changement de nom ne réécrit aucun document déjà émis.', ico_ok))
a = bande(a, [
    nouveau('Profil de N. Roux après le changement de nom : le nom « %s » dans l’en-tête, la carte « Votre compte » et le champ, bandeau de réussite (%s l. 53).' % (NOUVEAU_NOM, RN)),
    '<b>Ajout</b> · « Un changement de nom ne réécrit aucun document déjà émis. » dit au bandeau comme sous le champ (%s l. 53).' % RN,
])
ecrire('images-module-10/N10.9-fenetre-changer-le-nom-apres.html', a)

# --- 2 fenêtre
s = titre(d109, 'Changer l’adresse de contact')
s = css_si_absent(s)
s = poser_fenetre(s, fenetre_mdp(
    ico_mail, 'Adresse e-mail de contact',
    '<li><span>Adresse actuelle</span><b>Aucune</b></li><li><span>Nouvelle adresse de contact</span><b>%s</b></li>' % NOUVELLE_ADRESSE,
    'Un simple contact : aucun lien de confirmation n’est envoyé, et elle ne sert ni à vous connecter, ni à retrouver votre accès.',
    'Confirmer'))
s = bande(s, [
    nouveau('Changer l’adresse de contact, fenêtre « Confirmer avec votre mot de passe » : la nouvelle adresse de contact, le mot de passe actuel demandé dans la fenêtre, aucun lien de confirmation (%s l. 53 et l. 54).' % RN),
    '<b>Ajout</b> · seules l’adresse de connexion du propriétaire et celle d’un expert-comptable de la société demandent une confirmation par lien : l’adresse de contact d’un vendeur n’en demande aucun (%s l. 54).' % RN,
    '<b>Ajout</b> · « Un simple contact : … ne sert ni à vous connecter, ni à retrouver votre accès » (texte de la carte de la page de départ).',
    '<b>Données fixes</b> · « %s » est l’adresse d’exemple écrite dans la fenêtre ; le fond est la page de départ telle qu’elle est.' % NOUVELLE_ADRESSE,
])
ecrire('images-module-10/N10.9-fenetre-changer-l-adresse-de-contact.html', s)

# --- 2 après
a = d109
a = titre(a, 'Adresse de contact enregistrée')
a = css_si_absent(a)
a = rep(a, 'id="contact" name="contact" type="email" value=""', 'id="contact" name="contact" type="email" value="%s"' % NOUVELLE_ADRESSE)
a = rep(a, '<div class="page-m1">', '<div class="page-m1">' + ok_bandeau('Votre adresse de contact est enregistrée. Elle ne sert ni à vous connecter, ni à retrouver votre accès.', ico_ok))
a = bande(a, [
    nouveau('Profil de N. Roux après l’enregistrement de l’adresse de contact : l’adresse dans le champ, bandeau de réussite (%s l. 53 et l. 54).' % RN),
    '<b>Ajout</b> · un simple contact, sans lien de confirmation : elle ne sert ni à se connecter, ni à retrouver son accès (%s l. 54).' % RN,
])
ecrire('images-module-10/N10.9-fenetre-changer-l-adresse-de-contact-apres.html', a)

# ================================================================== 3 : fiche du modèle après « Détacher »
D1912 = 'images-module-19/N19.12-fiche-modele-detacher.html'
f = lire(D1912)
f = titre(f, 'Fiche du modèle · déclinaison détachée')
f = sans_fenetre(f)
f = css_si_absent(f)
i = f.find('<div class="mg-case"><div class="mg-case__tete"><span class="mg-case__nom">Bleu</span>')
k = f.find('Détacher</button></div>', i) + len('Détacher</button></div>')
assert i > 0 and k > i
f = f[:i] + f[k:]
f = rep(f, 'Modèle · 3 déclinaisons suivies en stock', 'Modèle · 2 déclinaisons suivies en stock')
f = rep(f, '<header class="fi-hd">', ok_bandeau('CCU-IP15-BLE est détachée de ce modèle. La fiche, ses documents et son stock n’ont pas changé.', ico_ok, True) + '<header class="fi-hd">')
f = bande(f, [
    nouveau('fiche du modèle « Coque cuir iPhone 15 » juste après « Détacher » : la déclinaison Bleu CCU-IP15-BLE n’y est plus, le modèle garde Noir et Marron, bandeau de réussite (catalogue.md l. 52).'),
    '<b>Ajout</b> · une fiche se détache de son modèle sans rien changer de ses documents ni de son stock ; le modèle n’a plus que ses autres déclinaisons, et la fiche détachée reste un produit à part entière (catalogue.md l. 52).',
])
ecrire('images-module-19/N19.12-fiche-modele-detacher-apres.html', f)

# ================================================================== 5 et 6 : modèle répété
D614 = 'images-module-06/N6.14-modele-repete.html'
m = lire(D614)
PLAY = '<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.25 5.653c0-.856.917-1.398 1.667-.986l11.54 6.347a1.125 1.125 0 0 1 0 1.972l-11.54 6.347a1.125 1.125 0 0 1-1.667-.986V5.653Z"/></svg>'
DV = 'documents-de-vente.md'
ACTIF = '<span class="pastille pastille--ok pastille--petite"><span class="pastille__point"></span>Actif</span>'
PAUSE = svg_avant(m, 'Suspendre</a>')

# --- 5 suspendu
s = titre(m, 'Modèle répété suspendu')
s = css_si_absent(s)
s = rep(s, ACTIF, '<span class="pastille pastille--attention pastille--petite"><span class="pastille__point"></span>Suspendu</span>')
s = rep(s, '<a class="bouton bouton--secondaire" href="#">' + PAUSE + 'Suspendre</a>', '<a class="bouton bouton--secondaire" href="#">' + PLAY + 'Reprendre</a>')
s = rep(s, 'Chaque date prévue, PILIQI prépare le brouillon de la facture dans cet établissement ; aucune facture ne s’émet d’elle-même.',
        'Tant que le modèle est suspendu, PILIQI ne prépare aucun brouillon ; les factures déjà préparées restent, et aucune facture ne s’émet d’elle-même.')
s = rep(s, '<div class="page-m1 nouveau-ecran">', '<div class="page-m1 nouveau-ecran">' + ok_bandeau('Le modèle est suspendu : PILIQI ne prépare plus de brouillon tant qu’il l’est.', ico_ok, True))
s = bande(s, [
    nouveau('modèle répété « SAS Nettoyage Pro Est » juste après « Suspendre » : état « Suspendu », plus aucun brouillon préparé tant qu’il l’est, boutons « Reprendre » et « Arrêter », bandeau de réussite (%s l. 118).' % DV),
    '<b>Ajout</b> · un modèle répété se suspend, reprend ou s’arrête, et ne se supprime jamais ; la préparation des brouillons ne lit que les modèles actifs (%s l. 116 et l. 118).' % DV,
    '<b>Ajout</b> · le brouillon déjà préparé le 03/12/2027 reste dans « Factures préparées » (%s l. 118).' % DV,
])
ecrire('images-module-06/N6.14-modele-repete-suspendu.html', s)

# --- 6 confirmation d'arrêt
s = titre(m, 'Arrêter un modèle répété')
s = css_si_absent(s)
cons = ['PILIQI ne prépare plus aucun brouillon.',
        'Les factures déjà préparées restent.',
        'Le modèle ne se supprime pas : il reste consultable, en lecture seule.',
        'Il ne reprend plus.']
li = ''.join('<li>%s<span>%s</span></li>' % (CHECK18.replace('width="18" height="18"', 'width="20" height="20"'), t) for t in cons)
ico_arret = '<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.008v.008H12v-.008Z"/></svg>'
fen = (
    '<div class="voile voile--centre"><section class="fenetre" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
    '<div class="fenetre__tete"><span class="fenetre__icone fenetre__icone--attention">%s</span><div class="fenetre__titres">'
    '<h2 class="fenetre__titre" id="titre-fenetre">Arrêter ce modèle répété ?</h2>'
    '<p class="fenetre__sous-titre">SAS Nettoyage Pro Est · Entretien de la flotte de téléphones (forfait mensuel)</p></div>'
    '<button type="button" class="bouton-fermer" aria-label="Fermer">%s</button></div>'
    '<div class="fenetre__corps"><ul class="consequences">%s</ul></div>'
    '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--danger" href="#">Arrêter</a></div>'
    '</section></div>'
) % (ico_arret, ico_fermer, li)
s = poser_fenetre(s, fen)
s = bande(s, [
    nouveau('confirmation « Arrêter ce modèle répété ? » sur la fiche du modèle : ce que fait l’arrêt, « Annuler » et « Arrêter » (%s l. 118).' % DV),
    '<b>Ajout</b> · un modèle répété s’arrête et ne se supprime jamais ; l’arrêt est irréversible, donc confirmé (%s l. 118 ; ecrans.md l. 65).' % DV,
    '<b>Ajout</b> · plus aucun brouillon ne se prépare, les factures déjà préparées restent (%s l. 116 et l. 118).' % DV,
])
ecrire('images-module-06/N6.14-modele-repete-arreter.html', s)

# --- 6 après : arrêté
a = m
a = titre(a, 'Modèle répété arrêté')
a = css_si_absent(a)
a = rep(a, ACTIF, '<span class="pastille pastille--neutre pastille--petite"><span class="pastille__point"></span>Arrêté</span>')
j = a.find('<div class="acts">')
assert j > 0
k = a.find('</div></div>', j) + len('</div></div>')
a = a[:j] + a[k:]
a = rep(a, 'Chaque date prévue, PILIQI prépare le brouillon de la facture dans cet établissement ; aucune facture ne s’émet d’elle-même.',
        'Ce modèle est arrêté : il ne prépare plus de brouillon et ne reprend plus. Les factures déjà préparées restent.')
a = rep(a, '<div class="page-m1 nouveau-ecran">', '<div class="page-m1 nouveau-ecran">' + ok_bandeau('Le modèle est arrêté : plus aucun brouillon ne sera préparé.', ico_ok, True))
a = bande(a, [
    nouveau('modèle répété « SAS Nettoyage Pro Est » juste après « Arrêter » : état « Arrêté », en lecture seule, sans bouton, bandeau de réussite (%s l. 118).' % DV),
    '<b>Ajout</b> · un modèle arrêté ne se supprime pas et ne reprend plus ; il reste consultable avec ses factures préparées (%s l. 118).' % DV,
])
ecrire('images-module-06/N6.14-modele-repete-arreter-apres.html', a)

# ================================================================== 7 : remise de fidélité appliquée
D616 = 'images-module-06/N6.16-remise-de-fidelite-proposee.html'
r = lire(D616)
PR = 'prix-et-tva.md'
r = titre(r, 'Remise de fidélité appliquée')
r = css_si_absent(r)
r = rep(r, '<span class="hp">Référence : ECO-BT</span>', '<span class="hp">Référence : ECO-BT</span><span class="hp">Fidélité −2,00 € · TTC de la ligne 37,90 €</span>')
r = rep(r, '<span class="hp">Référence : COQ-IP15</span>', '<span class="hp">Référence : COQ-IP15</span><span class="hp">Fidélité −0,99 € · TTC de la ligne 18,91 €</span>')
r = rep(r, 'Total HT 49,83 € · TVA 9,97 € · Total TTC 59,80 €', 'Total HT 47,34 € · TVA 9,47 € · Total TTC 56,81 €')
m_b = re.search(r'<div class="alerte alerte--info" role="status">(<svg.*?</svg>)<div class="alerte__texte rf-bandeau">.*?</div></div></div>', r, re.S)
assert m_b
nouveau_b = ('<div class="alerte alerte--ok" role="status">%s<div class="alerte__texte rf-bandeau">'
             '<p><b>Remise de fidélité appliquée : 5 %%</b></p>'
             '<p>Lucas Bernard : 512,50 € HT depuis le 01/11/2027 · Seuil 500,00 €</p>'
             '<p>Fidélité −2,99 € sur 59,80 € · total à payer 56,81 €</p></div></div>') % m_b.group(1)
r = r.replace(m_b.group(0), nouveau_b)
r = rep(r, '<span class="lb">Remise sur le total</span><span class="fi-in"><input inputmode="decimal" placeholder="0" value="0"/>',
        '<span class="lb">Remise sur le total <span class="pastille pastille--accent pastille--petite">Fidélité</span></span><span class="fi-in"><input inputmode="decimal" placeholder="0" value="5"/>')
r = rep(r, '<p class="pg-total">Total à payer <b>59,80 €</b></p>', '<p class="pg-total">Total à payer <b>56,81 €</b></p>')
r = rep(r, 'placeholder="59,80" value="59,80"', 'placeholder="56,81" value="56,81"')
assert '59,80' in r  # reste : « sur 59,80 € » (bandeau) et le TTC avant remise dans le texte de la ligne
r = bande(r, [
    nouveau('caisse de Montreuil juste après « Appliquer 5 %% » : la remise de fidélité inscrite sur le total, marquée « Fidélité », le total du ticket recalculé une seule fois, ligne par ligne (catalogue.md l. 83 ; %s l. 75 à l. 77).' % PR),
    '<b>Ajout</b> · la remise de 5 %% sur le total (2,99 € sur 59,80 €) se répartit sur les lignes au prorata de leur TTC, par cumul, au centime : −2,00 € sur les écouteurs (39,90 € → 37,90 €) et −0,99 € sur la coque (19,90 € → 18,91 €) (%s l. 77).' % PR,
    '<b>Ajout</b> · le calcul reste ligne par ligne, en centimes entiers : écouteurs HT 31,58 € + TVA 6,32 € ; coque HT 15,76 € + TVA 3,15 € ; total HT 47,34 € · TVA 9,47 € · TTC 56,81 € (%s l. 75 et l. 76).' % PR,
    '<b>Ajout</b> · marque « Fidélité » sur la remise du total ; le bouton « Appliquer 5 % » disparaît une fois la remise inscrite ; la remise faite ne se recalcule jamais (catalogue.md l. 83).',
])
ecrire('images-module-06/N6.16-remise-de-fidelite-appliquee.html', r)

# ================================================================== 4 : menu du compte d'une inscription close
D_X1 = 'images-module-2/X1-inscription-close.html'
x = lire(D_X1)
x = titre(x, 'Menu du compte · inscription close')
x = css_si_absent(x, avec_annotation=True)
ico_dl = '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"></path></svg>'
ico_profil = '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M15.75 6a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0ZM4.501 20.118a7.5 7.5 0 0 1 14.998 0A17.933 17.933 0 0 1 12 21.75c-2.676 0-5.216-.584-7.499-1.632Z"></path></svg>'
ico_sortie = '<svg aria-hidden="true" class="i" fill="none" height="20" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" viewbox="0 0 24 24" width="20"><path d="M15.75 9V5.25A2.25 2.25 0 0 0 13.5 3h-6a2.25 2.25 0 0 0-2.25 2.25v13.5A2.25 2.25 0 0 0 7.5 21h6a2.25 2.25 0 0 0 2.25-2.25V15m3 0 3-3m0 0-3-3m3 3H9"></path></svg>'
pop = ('<div class="pop wide" id="pop" style="width:min(360px,calc(100vw - 24px));top:62px;right:16px;left:auto">'
       '<div class="pop-h">J. Lambert<small style="display:block;font-weight:400;color:var(--tx3)">Inscription close · SARL Garage Lambert</small></div>'
       '<div class="fi-ddl"><button data-a="go" type="button">%s Télécharger mes données</button>'
       '<button data-a="go" type="button">%s Votre profil</button><div class="sep"></div>'
       '<button data-a="umout" type="button">%s Déconnexion</button></div></div>') % (ico_dl, ico_profil, ico_sortie)
x = rep(x, '</main></div></body>', '</main>' + pop + '</div></body>')
x = rep(x, '</head>', '<style>#app:has(>#pop){position:relative}#app>#pop.pop{position:absolute}#pop .pop-h{flex-wrap:wrap}</style></head>')
aside = ('<aside class="annotation" aria-label="Annotation de maquette"><p class="annotation__titre">Annotation de maquette · ne se code pas</p>'
         '<ul class="annotation__liste"></ul></aside>')
x = rep(x, '<body data-sp="soc">', '<body data-sp="soc">' + aside)
IV = 'inscription-et-verification.md'
x = bande(x, [
    nouveau('menu du compte ouvert de J. Lambert, compte d’une inscription close, par-dessus la page « Inscription close » : seulement « Télécharger mes données », « Votre profil » et « Déconnexion » (%s l. 50).' % IV),
    '<b>Ajout</b> · connecté, un compte d’une inscription close ne voit qu’une page « Inscription close le JJ/MM/AAAA », avec ces trois entrées : le menu n’a ni établissements, ni thème, ni aide (%s l. 50).' % IV,
])
ecrire('images-module-2/X1-inscription-close-menu-du-compte.html', x)

# ================================================================== 8 : profil de S. Marchetti, double authentification en service
D2F = 'images-module-2/N2-fenetre-mettre-service-double-authentification-e-apres.html'
e = lire(D2F)
e = titre(e, 'Profil · double authentification en service')
e = sans_fenetre(e)
e = css_si_absent(e)
p6 = lire('images-module-2b/P6-profil-codes-de-secours-autre-compte.html')
PIED_2FA = re.search(r'<div class="carte__pied"><a class="bouton bouton--secondaire" href="#"><svg.*?</svg>Générer de nouveaux codes.*?Désactiver</a></div>', p6, re.S).group(0)
p10 = lire('images-module-2b/P10-profil-expert-comptable-v2.html')
_i = p10.find('Vos données</h2>')
CARTE_DONNEES = p10[p10.rfind('<section class="carte">', 0, _i):p10.find('</section>', _i) + len('</section>')]
i = e.find('Double authentification</h2>')
dd = e.rfind('<section class="carte">', 0, i)
ff = e.find('</section>', i) + len('</section>')
sec = e[dd:ff]
ico_bouclier = svg_avant(sec, '</span><div class="etat-securite__textes">')
tete = sec[:sec.find('</div>') + 6]  # carte__tete
new_sec = (tete +
           '<div class="etat-securite etat-securite--ok"><span class="etat-securite__icone">%s</span><div class="etat-securite__textes">'
           '<span class="etat-securite__nom">Double authentification : en service</span>'
           '<span class="etat-securite__detail">Application d’authentification réglée le 03/12/2027. Codes de secours : 10 sur 10 disponibles.</span></div>'
           '<span class="pastille pastille--ok"><span class="pastille__point"></span>En service</span></div>%s</section>%s') % (ico_bouclier, PIED_2FA, CARTE_DONNEES)
e = e[:dd] + new_sec + e[ff:]
e = rep(e, '<div class="page-m1">', '<div class="page-m1">' + ok_bandeau('La double authentification est en service. Vos codes de secours sont en service.', ico_ok))
e = bande(e, [
    nouveau('profil de S. Marchetti, expert-comptable de SAS Maison Ferrand, juste après « Terminer » : « Double authentification : en service », codes de secours en service (10 sur 10), bandeau de réussite (%s l. 33 et l. 37).' % RN),
    '<b>Ajout</b> · un lot de codes de secours n’est en service qu’après « Terminer » ; la double authentification est facultative pour ce compte (%s l. 33 et l. 37).' % RN,
    '<b>Ajout</b> · « Générer de nouveaux codes », « Changer d’application » et « Désactiver » : la double authentification est proposée, non obligatoire, à ce compte, qui peut donc la désactiver ; chacun demande le mot de passe actuel et un code de l’application ou un code de secours (%s l. 33 et l. 36).' % RN,
    '<b>Ajout</b> · « Vos données · Télécharger mes données », comme sur le profil de l’expert-comptable (%s l. 59).' % RN,
    '<b>Données fixes</b> · 03/12/2027 est le jour des autres images du profil.',
])
ecrire('images-module-2/N2-profil-expert-comptable-2fa-en-service.html', e)
print('ok')

import sys; sys.path.insert(0,'.')
from lib_c import *
n25 = rd(ec('images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html'))
ref = rd(ec('images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html'))
n31 = rd(ec('images-module-03/N3.1-regime-de-tva.html'))
e31 = rd(ec('images-module-03/E3.1-parametres-fiscaux-regime-non-choisi.html'))
n36 = rd(ec('images-module-03/N3.6-changement-numero-tgca-ou-etat-mensuel-trimestri.html'))

# --- cadre : N25.2 (en-tête, CSS), menu REF-14, Paramètres fiscaux allumé
nav = allume(get_nav(ref), 'Paramètres fiscaux')
base = replace_nav(n25, nav)
base = ensure_css(base, '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}', '.alerte--ok{')

# --- contenu : Paramètres fiscaux (E3.1), sans marques
main = get_main(e31)
main = main.replace('<div class="ajout" data-etiquette="Ajout">', '<div style="display:grid;gap:12px;margin:0 0 16px">')
base_main = main
fond = replace_main(base, base_main)
fond = strip_marques(fond)

# --- fenêtre : N3.1
w = n31[n31.find('<div class="voile voile--centre">'):n31.find('</body>')]
w = w.rstrip()
assert w.endswith('</div>') or True
w = sub1(w, r'<p class="fenetre__sous-titre">[^<]*</p>', '<p class="fenetre__sous-titre">Cabinet Exemple · SIREN 009 900 119</p>', 'sous-titre')
w = once(w, 'id="reg-reel" value="reg-reel" checked>', 'id="reg-reel" value="reg-reel">', 'precoche')
w = once(w, 'value="04/12/2027" inputmode="numeric" aria-describedby="date-effet-aide"><p class="champ__aide" id="date-effet-aide">Au plus tôt le 04/12/2027 : le lendemain de votre dernière vente.</p>',
         'value="01/01/2027" inputmode="numeric" aria-describedby="date-effet-aide"><p class="champ__aide" id="date-effet-aide">Un jour civil de la société, que chaque établissement applique à son minuit local.</p>', 'date')
conf = re.search(r'<div class="confirmation">.*?</div></div></div>', n36, flags=re.S).group(0)
w = once(w, '</div><div class="fenetre__pied">', conf.replace('</div></div></div>', '</div></div>') + '</div><div class="fenetre__pied">', 'confirmation')
w = once(w, '<a class="bouton bouton--secondaire" href="#">Annuler</a>', '<a class="bouton bouton--secondaire" href="#">Annuler</a>', 'annuler')

voile = w[:-len('</div>')]
assert voile.endswith('</section></div>'), voile[-60:]
def monter(d, voile_html):
    fin = '</div></body></html>'
    assert d.rstrip().endswith(fin)
    d = d.rstrip()
    return d[:-len(fin)] + voile_html + fin + '\n'

# ------------------------------------------------ page 1 : fenêtre
d = monter(fond, voile)
d = set_title(d, 'Régime de TVA · administration de la société du cabinet')
d = d.replace('<h1>Cabinet Exemple</h1>', '<h1>Cabinet Exemple</h1>')
d = ensure_css(d, MARQUES_CSS, '.marque--nouveau{')
lis = [
 nouvel('Régime de TVA de Cabinet Exemple', 'la fenêtre que « Choisir le régime de TVA » ouvre pour Claire D., propriétaire du cabinet, dans l’administration de sa société, sur les paramètres fiscaux : aucun régime n’est encore choisi, aucune carte ni aucun rythme n’est précoché (societe-et-etablissements.md l. 57 à 60)'),
 ajout('la société du cabinet est une société comme une autre : tant que son régime n’est pas choisi, PILIQI refuse toute opération commerciale réelle de ses établissements et le demande dans l’« À faire » et dans la liste d’étapes du propriétaire ; une fois choisi, il ne redevient jamais vide et ne change qu’avec une date d’effet, en ajout seul (societe-et-etablissements.md l. 58 à 60 ; tva-exigible-et-regimes.md l. 59).'),
 ajout('le rythme de la CA3 au réel normal se choisit, sans valeur par défaut, parmi mensuel et trimestriel (tva-exigible-et-regimes.md l. 78).'),
 ajout('la date d’effet est un jour civil de la société, que chaque établissement applique à son minuit local ; la pièce du service des impôts est facultative et gardée dix ans (tva-exigible-et-regimes.md l. 69 et l. 75).'),
 ajout('le code de la double authentification, même sur un appareil de confiance, confirme l’enregistrement ; jamais le mot de passe à sa place : l’écart avec la fenêtre du modèle N3.1, qui renvoie à une fenêtre de confirmation, est celui de la règle, qui le demande dans le geste (tva-exigible-et-regimes.md l. 74).'),
 ajout('en-tête de Claire D. et menu de la page de référence REF-14, « Paramètres fiscaux » allumé ; « Enregistrer » mène à la page d’après, où le régime est enregistré et l’étape cochée dans la liste du propriétaire (ecrans.md l. 100).'),
]
d = bande(d, lis)
wr(ec('images-module-13/R13.1-regime-de-tva-societe-du-cabinet.html'), d)

# ------------------------------------------------ page 1 - après
a = base
m = get_main(e31)
m = sub1(m, r'<div class="ajout" data-etiquette="Ajout">.*?</section></div>', lambda x: ok_alert('Régime de TVA enregistré : réel normal, déclaration trimestrielle (CA3), à compter du 01/01/2027.'), 'bloc a faire')
m = once(m, '<option selected="" value="">— Choisir —</option>', '<option value="">— Choisir —</option>', 'choisir')
m = once(m, '<option value="reel_normal_trimestriel">', '<option selected="" value="reel_normal_trimestriel">', 'trim')
a = replace_main(a, m)
a = strip_marques(a)
a = set_title(a, 'Régime de TVA enregistré · administration de la société du cabinet')
a = ensure_css(a, MARQUES_CSS, '.marque--nouveau{')
a = bande(a, [
 nouvel('Régime de TVA enregistré', 'les paramètres fiscaux de Cabinet Exemple après l’enregistrement du régime : le réel normal, déclaration trimestrielle (CA3), à compter du 01/01/2027, le bandeau de réussite à la place de l’alerte et de la carte « À faire » ; l’étape « Choisir le régime de TVA » est cochée dans la liste d’étapes du propriétaire, à l’accueil du cabinet (societe-et-etablissements.md l. 57 à 60 ; tva-exigible-et-regimes.md l. 59).'),
 ajout('l’alerte et la carte « À faire » « Choisir le régime de TVA de la société » ont disparu : le régime est choisi, et ses ventes n’y sont plus refusées (societe-et-etablissements.md l. 59 et l. 60).'),
])
wr(ec('images-module-13/R13.1-regime-de-tva-societe-du-cabinet-apres.html'), a)
print('ok')

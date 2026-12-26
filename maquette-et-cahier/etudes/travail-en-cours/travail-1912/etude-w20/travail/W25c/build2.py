import sys; sys.path.insert(0,'.')
from lib_c import *
n25 = rd(ec('images-module-26/N25.2-administration-societe-cabinet-vue-proprietaire.html'))
ref = rd(ec('images-module-1d/REF-14-menu-proprietaire-administration-du-cabinet.html'))
n35 = rd(ec('images-module-03/N3.5-saisie-ou-modification-credit-tva-depart-societe.html'))

nav = allume(get_nav(ref), 'Tableau de bord')
base = replace_nav(n25, nav)
base = ensure_css(base, CSS_MAQUETTE, '.voile--maquette')
base = ensure_css(base, '.alerte--ok{background:var(--m1-ok-fond);color:var(--m1-ok-texte)}', '.alerte--ok{')
base = ensure_css(base, MARQUES_CSS, '.marque--nouveau{')

ENTREE = ('<li data-a-faire="credit_de_tva_a_indiquer"><div class="t"><div class="hd"><span class="fi-badge warning">En attente</span><span class="gr">TVA</span></div>'
          '<p class="ph">Indiquez le crédit de TVA de votre dernière déclaration.</p>'
          '<p class="pr">Tant qu’il manque, la TVA à payer est une estimation sans crédit. Vous pouvez le déclarer pour n’importe quel trimestre depuis votre arrivée (4e trimestre 2026).</p></div>'
          '<button class="fi-btn sm" data-a="chcredgo" type="button">Saisir</button></li>')
main = get_main(n25)
# l'entrée vient après l'urgente et avant « Pour information »
main = once(main, '<li data-a-faire="mots_de_passe">', ENTREE + '<li data-a-faire="mots_de_passe">', 'entree')
fond = replace_main(base, main)
fond = strip_marques(fond)

# fenêtre : N3.5
w = n35[n35.find('<div class="voile voile--centre voile--maquette">'):n35.find('</body>')].rstrip()
voile = w[:-len('</div>')]
assert voile.endswith('</div></div>'), voile[-50:]
voile = once(voile, 'depuis le trimestre d’arrivée (1er trimestre 2027), une fois ce trimestre terminé.', 'depuis le trimestre d’arrivée (4e trimestre 2026), une fois ce trimestre terminé.', 'arrivee')
voile = once(voile, '<option>1er trimestre 2027</option><option>2e trimestre 2027</option><option selected>3e trimestre 2027</option>',
             '<option>4e trimestre 2026</option><option>1er trimestre 2027</option><option>2e trimestre 2027</option><option selected>3e trimestre 2027</option>', 'options')
voile = once(voile, 'Votre comptable le vérifiera : il sera « à vérifier par votre comptable ». Si vous changez ce montant, il devra le vérifier de nouveau.',
             'Aucun comptable ne le vérifie : il sera noté « non vérifié par un comptable ».', 'info')

def monter(d, v):
    fin = '</div></body></html>'
    d = d.rstrip()
    assert d.endswith(fin)
    return d[:-len(fin)] + v + fin + '\n'

d = monter(fond, voile)
d = set_title(d, 'Crédit de TVA de départ · administration de la société du cabinet')
d = bande(d, [
 nouvel('Crédit de TVA de départ de Cabinet Exemple', 'la fenêtre « Indiquer mon crédit de TVA » que « Saisir » de l’« À faire » ouvre pour Claire D., propriétaire du cabinet, dans l’administration de sa société : la déclaration choisie et son solde, négatif pour un crédit, 0,00 € sans crédit (prorata-et-credit-de-tva.md l. 36 à 38 ; declaration-de-tva.md l. 19)'),
 ajout('la société du cabinet est une société comme une autre : l’étape « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » de la liste du propriétaire et une ligne de son « À faire » le rappellent tant qu’aucun crédit n’est indiqué (declaration-de-tva.md l. 19).'),
 ajout('la déclaration se choisit parmi celles depuis la période de l’arrivée, une fois la période terminée : Cabinet Exemple, validé le 28/12/2026, trimestriel, a ses quatre derniers trimestres, du 4e trimestre 2026 au 3e trimestre 2027 ; −250,00 € est un exemple (prorata-et-credit-de-tva.md l. 37 et l. 38).'),
 ajout('un cabinet n’est le client d’aucun cabinet : la société n’a pas de comptable, et le crédit saisi par son propriétaire est noté « non vérifié par un comptable », à la place de « à vérifier par votre comptable » du modèle N3.5 (prorata-et-credit-de-tva.md l. 45).'),
 ajout('en-tête de Claire D. et menu de la page de référence REF-14, « Tableau de bord » allumé ; « Enregistrer » mène à la page d’après (ecrans.md l. 100).'),
])
wr(ec('images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet.html'), d)

# après
a = base
m = get_main(n25)
m = once(m, '<header class="fi-hd">', '<div style="margin:0 0 16px">' + ok_alert('Votre crédit de TVA de départ est enregistré : il est non vérifié par un comptable.') + '</div><header class="fi-hd">', 'bandeau')
MSG = ('<div class="piliqi-credit__message piliqi-credit__message--info" data-message-de-la-tva="non_verifie" role="status">'
       '<p class="piliqi-credit__titre">Votre crédit de TVA de départ est non vérifié par un comptable</p>'
       '<p>Vous avez indiqué −250,00 € pour votre déclaration du 3e trimestre 2027. Tant qu’un comptable ne l’a pas confirmé, la TVA à payer reste une estimation.</p>'
       '<div class="piliqi-credit__actions"><button class="fi-btn sm" data-a="chcredgo" type="button">Modifier mon crédit de TVA</button></div></div>')
m = once(m, '</ul></div></section><section class="fi-sec"><div class="sh2"><div class="tt"><h3><svg', '</ul></div></section>' + MSG + '<section class="fi-sec"><div class="sh2"><div class="tt"><h3><svg', 'message') if False else m
# le message se pose après la section « À faire » (la première section pg-sec-ic)
i = m.find('</ul></div></section>', m.find('pg-afaire'))
m = m[:i+len('</ul></div></section>')] + MSG + m[i+len('</ul></div></section>'):]
a = replace_main(a, m)
a = strip_marques(a)
a = set_title(a, 'Crédit de TVA de départ enregistré · administration de la société du cabinet')
a = bande(a, [
 nouvel('Crédit de TVA de départ enregistré', 'le tableau de bord de l’administration de la société de Cabinet Exemple après l’indication du crédit de TVA de départ : le bandeau de réussite, la ligne « Saisir » sortie de l’« À faire », le message qui dit l’état du crédit (prorata-et-credit-de-tva.md l. 36 et l. 45 ; declaration-de-tva.md l. 19).'),
 ajout('l’état du crédit se lit à chaque affichage : saisi par le propriétaire d’une société sans comptable, il est « non vérifié par un comptable » ; la TVA à payer reste une estimation tant qu’un comptable ne l’a pas confirmé (prorata-et-credit-de-tva.md l. 41 et l. 45).'),
 ajout('l’étape « Votre TVA avant PILIQI : avez-vous un crédit de TVA ? » est cochée dans la liste d’étapes du propriétaire, à l’accueil du cabinet (declaration-de-tva.md l. 19).'),
])
wr(ec('images-module-13/R13.1-credit-de-tva-de-depart-societe-du-cabinet-apres.html'), a)
print('ok')

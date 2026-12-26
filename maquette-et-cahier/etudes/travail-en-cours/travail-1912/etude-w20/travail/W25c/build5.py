import sys; sys.path.insert(0,'.')
from lib_c import *
f94 = rd(ec('images-module-09/F9.4-dossier-du-cabinet-date-de-l-obligation.html'))
n182 = rd(ec('images-module-18/N18.2-revue-annuelle-vigilance-dossier.html'))
assert 'Préparer le bilan d’ouverture' in f94

base = strip_marques(f94)
base = ensure_css(base, MARQUES_CSS, '.marque--nouveau{')
base = ensure_css(base, '.case13{display:flex;align-items:flex-start;gap:10px;font-size:14px;line-height:20px;color:var(--tx);min-width:0}.case13 input{margin-top:3px;width:17px;height:17px;flex:none;accent-color:var(--ac)}.case13 small{display:block;font-size:12.5px;line-height:17px;color:var(--tx2)}.risque5{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end}.risque5 .champ{flex:1 1 200px}.risque5__suite{display:grid;gap:6px;flex:1 1 200px;min-height:40px;align-content:end}.risque5__suite .champ__libelle{font-weight:600}body[data-sp="cab"]{--m1-bouton:var(--p700);--m1-bouton-survol:var(--p800)}@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) body[data-sp="cab"]{--m1-bouton:var(--p700);--m1-bouton-survol:var(--p600)}}:root[data-theme="dark"] body[data-sp="cab"]{--m1-bouton:var(--p700);--m1-bouton-survol:var(--p600)}', '.risque5{')

# morceaux de la fenêtre du modèle N18.2
ico = re.search(r'<span class="fenetre__icone">.*?</span>', n182, flags=re.S).group(0)
fermer = re.search(r'<button type="button" class="bouton-fermer" aria-label="Fermer">.*?</button>', n182, flags=re.S).group(0)
check = re.search(r'<a class="bouton bouton--principal" href="#">(<svg.*?</svg>)', n182, flags=re.S).group(1)
doc_svg = '<svg class="i" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19.5 14.25v-2.625a3.375 3.375 0 0 0-3.375-3.375h-1.5A1.125 1.125 0 0 1 13.5 7.125v-1.5a3.375 3.375 0 0 0-3.375-3.375H8.25m0 12.75h7.5m-7.5 3H12M10.5 2.25H5.625c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125V11.25a9 9 0 0 0-9-9Z"/></svg>'
clip = '<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m18.375 12.739-7.693 7.693a4.5 4.5 0 0 1-6.364-6.364l10.94-10.94A3 3 0 1 1 19.5 7.372L8.552 18.32m.009-.01-.01.01m5.699-9.941-7.81 7.81a1.5 1.5 0 0 0 2.112 2.13"/></svg>'
upl = '<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5"/></svg>'

fen = ('<div class="voile voile--centre"><section class="fenetre fenetre--large" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
 '<div class="fenetre__tete">' + ico + '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Identification du client</h2>'
 '<p class="fenetre__sous-titre">Dossier 0719 · SARL Boulangerie des Quais</p></div>' + fermer + '</div>'
 '<div class="fenetre__corps" style="display:grid;gap:14px">'
 '<p class="champ__aide">Vigilance anti-blanchiment : à faire avant d’accepter la mission. Elle ne se lit que par le signataire, le responsable du dispositif et le propriétaire ; le client ne la voit jamais.</p>'
 '<div class="champ"><label class="champ__libelle" for="idc">Identité légale du client</label>'
 '<input class="champ__saisie" id="idc" type="text" value="SARL Boulangerie des Quais · SIREN 004 981 270 · L. Marchand, gérante">'
 '<p class="champ__aide">Le client n’est pas encore lié au cabinet : l’identité se saisit.</p></div>'
 '<div class="champ"><span class="champ__libelle">Pièce d’identité du dirigeant</span>'
 '<div class="piece">' + clip + '<div class="piece__texte"><span class="piece__nom">carte-identite-l-marchand.pdf</span>'
 '<span class="piece__detail">PDF · gardée cinq ans après la fin de la relation avec le client</span></div>'
 '<a class="bouton bouton--secondaire bouton--petit" href="#">' + upl + 'Choisir un fichier</a></div></div>'
 '<div class="champ"><label class="champ__libelle" for="be">Bénéficiaire effectif</label>'
 '<input class="champ__saisie" id="be" type="text" value="L. Marchand · 100 % du capital et des droits de vote">'
 '<p class="champ__aide">Il se saisit : PILIQI ne lit pas le registre des bénéficiaires effectifs.</p></div>'
 '<div class="risque5"><div class="champ"><label class="champ__libelle" for="nr">Niveau de risque</label>'
 '<select class="champ__saisie" id="nr"><option>Faible</option><option selected>Moyen</option><option>Élevé</option></select></div>'
 '<div class="risque5__suite"><span class="champ__libelle">Vigilance qui en suit</span><span><span class="pastille pastille--info"><span class="pastille__point"></span>Vigilance standard</span></span></div></div>'
 '<label class="case13"><input type="checkbox"><span>Personne politiquement exposée ou pays listé<small>Accepter la mission demande alors l’accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier.</small></span></label>'
 '<div class="champ"><label class="champ__libelle" for="dc">Décision</label><select class="champ__saisie" id="dc"><option selected>Accepter la mission</option><option>Refuser la mission</option></select></div>'
 '<p class="champ__aide">La lettre de mission ne se signe qu’une fois l’identification et le niveau de risque enregistrés.</p></div>'
 '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">' + check + 'Enregistrer l’identification</a></div></section></div>')

def monter(d, v):
    fin = '</div></body></html>'
    d = d.rstrip()
    assert d.endswith(fin)
    return d[:-len(fin)] + v + fin + '\n'

d = monter(base, fen)
d = set_title(d, 'Identification du client · vigilance du dossier 0719')
d = bande(d, [
 nouvel('Identification du client (vigilance)', 'la fenêtre que « Vérifier l’identité » ouvre sur l’étape 1 de la mise en place du dossier 0719, SARL Boulangerie des Quais, pour Claire D., propriétaire du cabinet et signataire du dossier : identité du client, pièce d’identité du dirigeant, bénéficiaire effectif, niveau de risque avec la vigilance qui en suit, décision d’accepter la mission (equipe-du-cabinet.md l. 30).'),
 ajout('le niveau de risque se choisit parmi « Faible », « Moyen » et « Élevé », sans valeur précochée ; il est montré choisi dans l’exemple, et PILIQI montre à côté, sans choix, la vigilance qui en suit : « Vigilance standard » pour « Faible » et « Moyen », « Vigilance renforcée » pour « Élevé » et pour une personne politiquement exposée ou un pays listé (equipe-du-cabinet.md l. 30).'),
 ajout('pour une personne politiquement exposée ou un pays listé, accepter la mission demande en plus l’accord du responsable du dispositif ou du propriétaire, inscrit au journal du dossier ; la lettre de mission ne se signe qu’une fois l’identification et le niveau de risque enregistrés (equipe-du-cabinet.md l. 30).'),
 ajout('le client n’est pas encore lié : l’identité légale se saisit, sans « Reprendre l’identité légale », que la règle réserve à un client lié ; le bénéficiaire effectif se saisit toujours, PILIQI ne lisant pas son registre (equipe-du-cabinet.md l. 50).'),
 ajout('la vigilance ne se lit que par son signataire, le responsable du dispositif et le propriétaire ; le client ne la voit jamais ; pièces et décisions se gardent cinq ans après la fin de la relation (equipe-du-cabinet.md l. 49 et l. 76).'),
 ajout('la fenêtre est celle de la revue annuelle N18.2, sans motif de changement de niveau ni date de prochaine revue : il s’agit de la première identification, non d’une revue (equipe-du-cabinet.md l. 30 et l. 51).'),
])
wr(ec('images-module-09/R9.4-identification-du-client-vigilance.html'), d)

# après : étape 1 faite
a = base
li1 = re.search(r'<li class=""><span class="obn">1</span>.*?</li>', a, flags=re.S).group(0)
new1 = ('<li class="ok"><span class="obn">1</span><div class="obt"><b>Identification du client (vigilance LCB-FT)</b>'
        '<p>Pièce d’identité du dirigeant, bénéficiaires effectifs, niveau de risque : à faire avant d’accepter la mission.</p>'
        '<p class="okline">' + re.search(r'<svg.*?</svg>', re.search(r'<span class="chip ok s">.*?</span>', a, flags=re.S).group(0), flags=re.S).group(0).replace('width="', 'width="') +
        ' Identification enregistrée : niveau de risque « Moyen », vigilance standard, mission acceptée.</p></div>'
        '<div class="oba"><span class="chip ok s">' + re.search(r'<svg.*?</svg>', re.search(r'<span class="chip ok s">.*?</span>', a, flags=re.S).group(0), flags=re.S).group(0) + 'Fait</span></div></li>')
a = a.replace(li1, new1)
a = once(a, '<span class="chip warn">Mise en place · 0/6</span>', '<span class="chip warn">Mise en place · 1/6</span>', 'chip')
a = once(a, 'aria-valuenow="0"', 'aria-valuenow="17"', 'meter')
a = once(a, '<i style="width:0%"></i>', '<i style="width:17%"></i>', 'barre')
a = once(a, '<b>0 sur 6</b> étapes faites', '<b>1 sur 6</b> étapes faites', 'compteur')
# la lettre de mission peut être envoyée : l'identification est enregistrée
a = once(a, ' disabled="" title="Identifiez d’abord le client"', '', 'envoyer')
a = once(a, '<div class="tabp"><div class="ph2">', '<div class="tabp">' + bandeau_ok('Identification enregistrée', 'Dossier 0719 : niveau de risque « Moyen », vigilance standard, mission acceptée.') + '<div class="ph2">', 'bandeau')
a = set_title(a, 'Identification enregistrée · mise en place du dossier 0719')
a = bande(a, [
 nouvel('Identification du client enregistrée', 'la mise en place du dossier 0719 après l’enregistrement de l’identification : l’étape 1 est faite, « 1 sur 6 étapes faites », et « Envoyer pour signature » devient possible, la lettre de mission ne se signant qu’une fois l’identification et le niveau de risque enregistrés (equipe-du-cabinet.md l. 30).'),
 ajout('la page est celle de Claire D., propriétaire du cabinet et signataire du dossier, qui lit la vigilance ; le chef de mission et le collaborateur comptable y déposent des éléments sans la lire, et le client ne la voit jamais (equipe-du-cabinet.md l. 49).'),
])
wr(ec('images-module-09/R9.4-identification-du-client-vigilance-apres.html'), a)
print('ok')

import sys, shutil
from pathlib import Path
D = Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-23')
ICI = Path(__file__).resolve().parent
src = D / 'N23.3-page-publique-a-payer.html'
t = src.read_text(encoding='utf-8')
sv = ICI / 'N23.3-page-publique-a-payer.avant-w9.html'
if not sv.exists():
    shutil.copy2(src, sv)
t = sv.read_text(encoding='utf-8')
R1 = "integrations-et-paiement-en-ligne.md, « Stripe.js se charge sur la seule page »"
ancre_carte = '<section class="lp-carte"><div class="lp-btns"><a class="lp-btn" href="#">Payer 177,06 € sur la page de Stripe</a></div>'
assert t.count(ancre_carte) == 1
CARTE = ('<section aria-labelledby="lp-traceurs-t" class="lp-carte"><h2 id="lp-traceurs-t">Traceurs de Stripe</h2>'
         '<p>Stripe, qui reçoit votre paiement, propose de déposer sur cet appareil des traceurs contre la fraude à la carte.</p>'
         '<div class="lp-btns"><button class="lp-btn lp-btn--sec" type="button">Accepter</button><button class="lp-btn lp-btn--sec" type="button">Refuser</button></div>'
         '<p class="lp-gris">Que vous acceptiez ou non, vous pouvez payer sur la page de Stripe. <a href="#">En savoir plus sur ces traceurs</a></p></section>')
ancre_bande = '</li></ul></aside>'
assert t.count(ancre_bande) == 1
B1 = [
 "<li><b>Ajout</b> · carte « Traceurs de Stripe » avant « Payer » : « Stripe, qui reçoit votre paiement, propose de déposer sur cet appareil des traceurs contre la fraude à la carte. », « Accepter » et « Refuser », deux boutons de même forme, et le lien « En savoir plus sur ces traceurs » vers la mention d’information de la politique de confidentialité (" + R1 + " ; donnees-personnelles.md, « La politique de confidentialité, et la mention » ; décision de l’éditeur du 19/12/2026, S257-Q2 ; S257-Q7, option a).</li>",
 "<li><b>Ajout</b> · « Que vous acceptiez ou non, vous pouvez payer sur la page de Stripe. » : sans choix ou après « Refuser », rien de Stripe ne se charge et « Payer » mène quand même à la page de Stripe ; « Accepter » charge le script de Stripe dans le navigateur, sans appel au serveur ; le choix ne se garde pas et se redemande à chaque ouverture (" + R1 + ").</li>",
 "<li><b>Ajout</b> · « aucun témoin » de la ligne d’avant se lit « aucun témoin de PILIQI » : ceux de Stripe ne se posent qu’après « Accepter » (integrations-et-paiement-en-ligne.md, « Sa page ne montre que »).</li>",
]
p1 = t.replace(ancre_carte, CARTE + ancre_carte).replace(ancre_bande, '</li>' + ''.join(B1) + '</ul></aside>')
src.write_text(p1, encoding='utf-8')

def nouveau(nom, phrase, premiere, ligne):
    t2 = p1
    deb = t2.index('<ul class="annotation__liste">') + len('<ul class="annotation__liste">')
    fin = t2.index('</ul></aside>')
    t2 = t2[:deb] + premiere + ligne + t2[fin:]
    assert t2.count(CARTE) == 1
    t2 = t2.replace(CARTE, '<section aria-labelledby="lp-traceurs-t" class="lp-carte"><h2 id="lp-traceurs-t">Traceurs de Stripe</h2>'
                    '<p>' + phrase + '</p></section>')
    (D / (nom + '.html')).write_text(t2, encoding='utf-8')

nouveau('N23.3-page-publique-traceurs-refuses',
        'Vous avez refusé les traceurs de Stripe : rien de Stripe ne se charge sur cette page.',
        "<li><b class=\"marque marque--nouveau\">Nouvel écran</b> · page publique du lien de paiement de FAC-MTR-2027-000394 après « Refuser » : la carte « Traceurs de Stripe » le dit, et « Payer 177,06 € sur la page de Stripe » reste ; à 390 px : une colonne (" + R1 + ").</li>",
        "<li><b>Ajout</b> · « Vous avez refusé les traceurs de Stripe : rien de Stripe ne se charge sur cette page. » ; le choix ne se garde pas : à la prochaine ouverture du lien, la page le redemande (" + R1 + " ; S257-Q7, option a).</li>")
nouveau('N23.3-page-publique-traceurs-acceptes',
        'Vous avez accepté les traceurs de Stripe pour cette visite.',
        "<li><b class=\"marque marque--nouveau\">Nouvel écran</b> · page publique du lien de paiement de FAC-MTR-2027-000394 après « Accepter » : le script de Stripe se charge dans le navigateur, sans appel au serveur, et la carte « Traceurs de Stripe » le dit ; « Payer 177,06 € sur la page de Stripe » reste ; à 390 px : une colonne (" + R1 + ").</li>",
        "<li><b>Ajout</b> · « Vous avez accepté les traceurs de Stripe pour cette visite. » ; le choix ne se garde pas : à la prochaine ouverture du lien, la page le redemande (" + R1 + " ; S257-Q7, option a).</li>")
print('ok')

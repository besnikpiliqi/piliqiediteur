import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
s = lire('images-module-1d/images-module-09-E9.8-a-faire-de-la-societe.html')
s = nettoie(s)
i = s.find('<section class="pg-carte">'); j = s.find('</section>', i)
carte = s[i:j]
vals = re.findall(r'<title>[^<]*· CA HT : ([^<]*)</title>', carte)
assert len(vals) == 12
mois = ['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre']
rows = ''.join('<tr><td>%s 2027</td><td class="r">%s</td></tr>' % (mois[k], vals[k]) for k in range(12))
tab = '<table aria-label="Chiffre d’affaires HT par mois, au centime" class="pg-chiffres-t"><tbody>%s</tbody></table>' % rows
old = '<button class="fi-lk" data-a="grvoir" data-k="ca_mois">Voir les chiffres</button>'
assert carte.count(old) == 1
carte2 = carte.replace(old, '<button class="fi-lk" data-a="grvoir" data-k="ca_mois">Masquer les chiffres</button>' + tab)
s = s[:i] + carte2 + s[j:]
s = css(s, '.pg-chiffres-t{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}\n.pg-chiffres-t td{padding:6px 0;border-bottom:1px solid var(--ring)}\n.pg-chiffres-t td.r{text-align:right}')
s = titre(s, 'Chiffres détaillés d’un graphique')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Chiffres détaillés d’un graphique : la carte « Chiffre d’affaires HT par mois » déplie, sous son graphique, les douze mois au centime, et le bouton devient « Masquer les chiffres » (tableau-de-bord.md l. 79 ; ecrans.md l. 26).',
 '<b>Ajout</b> · « Voir les chiffres » se lit à l’écran, sans export CSV ni XLSX ni aucun bouton d’export (tableau-de-bord.md l. 89).',
 '<b>Ajout</b> · le geste ne change que l’affichage de données déjà dans la page : il n’appelle jamais le serveur (tableau-de-bord.md l. 87 ; ecrans.md l. 26).',
])
ecrire('images-module-24', 'N9.8-chiffres-detailles-graphique-tableau-bord', s)
liens('E007', [
 {"page":"N9.8-chiffres-detailles-graphique-tableau-bord","libelle":"Masquer les chiffres","cible":"affichage"}])
print(len(s))

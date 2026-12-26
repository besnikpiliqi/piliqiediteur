import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html'
P3 = lire('images-module-1d/images-module-2c-PR3-reconnaitre.html')
P4 = lire('images-module-2c/PR4-retirer.html')
def modal_de(m):
    i = m.find('<div id="modal">'); j = m.rfind('</body>')
    return m[i:j]
def base():
    s = lire(DEP)
    s = s.replace(' inert=""', '')
    s = nettoie(s)
    s = re.sub(r'<p class="sh" style="[^"]*">', '<p class="sh">', s)
    return s
def pose(s, modal):
    i = s.rfind('</body>')
    return s[:i] + modal + s[i:]
def ligne_actif(nom, par, le, der, ce_nav):
    return ('<tr ><td class="pr-c1"><span class="pr-nom">%s <span class="fi-badge success">Actif</span></span></td><td class="pr-nav">%s</td><td data-l="Reconnu par"><span class="pr-v">%s</span></td><td data-l="Le"><span class="pr-v">%s</span></td><td  data-l="Dernière connexion"><span class="pr-v">%s</span></td><td  data-l="Retiré"><span class="pr-v"><span class="ph">—</span></span></td><td class="pr-ra"><div class="ra"><button type="button" class="fi-lk danger" data-a="poret" data-id="x">Retirer</button></div></td></tr>'
            % (nom, '<span class="fi-badge info">Ce navigateur</span>' if ce_nav else '', par, le, der))
LIG_DEP = ligne_actif('Poste du cabinet', 'Claire D.', '12/03/2027', '03/12/2027', False)
# ---- E415 : Reconnaître ce navigateur
NOM = 'N2c-reconnaitre-ce-navigateur-etablissement-cabinet'
m3 = modal_de(P3)
m3 = re.sub(r'<div class="fi-banner pr-avert ajout">.*?</details></div>', '', m3, flags=re.S)
assert 'pr-avert' not in m3 and 'bulle-i' not in m3
m3 = m3.replace(' ajout', '').replace('ajout ', '')
m3 = rep(m3, 'placeholder="Caisse 1"', 'placeholder="Poste du cabinet"')
m3 = rep(m3, 'name="nom" type="text" value=""', 'name="nom" type="text" value="Bureau du cabinet"')
s = bande(base(), [
 NOUV + 'Fenêtre « Reconnaître ce navigateur » de « Postes reconnus » d’un établissement du cabinet : seule la propriétaire, Claire D., la voit ; un nom de poste à donner, « Reconnaître » ou « Annuler » (connexion-et-securite.md l. 76).',
 '<b>Ajout</b> · le nom du poste est le seul champ ; reconnaître le navigateur s’inscrit au journal d’audit (connexion-et-securite.md l. 76).',
 '<b>Ajout</b> · « Reconnaître ce navigateur » reste permis tant que l’équipe de l’établissement se gère, et se refuse dans un établissement cédé ou fermé pour cessation (connexion-et-securite.md l. 78).',
])
s = pose(s, m3)
s = titre(s, 'Reconnaître ce navigateur · établissement d’un cabinet'); s = marques_css(s)
ecrire('images-module-2c', NOM, s)
# page d'après : le poste figure dans la liste, « Ce navigateur »
a = base()
a = bande(a, [
 NOUV + 'Liste « Postes reconnus » d’un établissement du cabinet après « Reconnaître » : le navigateur de Claire D. figure comme « Bureau du cabinet », « Actif » et « Ce navigateur » (connexion-et-securite.md l. 75 et l. 76).',
 '<b>Ajout</b> · la ligne du nouveau poste garde sa dernière connexion, renouvelée à chaque connexion réussie depuis ce poste (connexion-et-securite.md l. 75).',
])
a = rep(a, LIG_DEP, ligne_actif('Bureau du cabinet', 'Claire D.', '03/12/2027', '03/12/2027', True) + LIG_DEP)
a = rep(a, 'Affichage de 1 à 1 sur 1 résultat', 'Affichage de 1 à 2 sur 2 résultats')
a = titre(a, 'Postes reconnus · navigateur reconnu, établissement d’un cabinet'); a = marques_css(a)
ecrire('images-module-2c', NOM + '-apres', a)
liens('E415', [
 {"page": NOM, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Reconnaître", "cible": "2c:" + NOM + "-apres"},
])
# ---- E416 : Retirer un poste
NOM2 = 'N2c-retirer-poste-etablissement-cabinet-fenetre'
m4 = modal_de(P4)
m4 = m4.replace(' ajout"', '"').replace('class="ajout"', '')
m4 = rep(m4, 'Comptoir arrière', 'Poste du cabinet', 2)
m4 = rep(m4, '<p class="fi-desc">Ce poste n’ouvrira plus aucun compte dont le mot de passe est encore son identifiant.</p>', '')
assert 'ajout' not in m4, re.findall(r'.{30}ajout.{30}', m4)
s = bande(base(), [
 NOUV + 'Fenêtre « Retirer le poste « Poste du cabinet » ? » d’un établissement du cabinet : elle dit que les sessions ouvertes depuis ce poste se ferment, sauf celle de qui retire (connexion-et-securite.md l. 77).',
 '<b>Ajout</b> · « Retirer » est toujours permis, même dans un établissement en lecture seule ; la fenêtre ne dit ni combien de sessions se ferment ni lesquelles (connexion-et-securite.md l. 77 et l. 78).',
 '<b>Retiré</b> · la phrase sur les comptes dont le mot de passe est encore leur identifiant : un membre du cabinet n’ouvre jamais son compte avec son identifiant (connexion-et-securite.md l. 74).',
])
s = pose(s, m4)
s = titre(s, 'Retirer un poste · établissement d’un cabinet'); s = marques_css(s)
ecrire('images-module-2c', NOM2, s)
a = base()
a = bande(a, [
 NOUV + 'Liste « Postes reconnus » d’un établissement du cabinet après « Confirmer » : « Poste du cabinet » est « Retiré », avec la date et qui l’a retiré, sans bouton « Retirer » (connexion-et-securite.md l. 75 et l. 77).',
 '<b>Ajout</b> · le retrait s’inscrit au journal d’audit ; la ligne du poste retiré s’efface un an après (connexion-et-securite.md l. 75 et l. 76).',
])
ret = ('<tr ><td class="pr-c1"><span class="pr-nom">Poste du cabinet <span class="fi-badge gray">Retiré</span></span></td><td class="pr-nav"></td><td data-l="Reconnu par"><span class="pr-v">Claire D.</span></td><td data-l="Le"><span class="pr-v">12/03/2027</span></td><td  data-l="Dernière connexion"><span class="pr-v">03/12/2027</span></td><td  data-l="Retiré"><span class="pr-v">Le 03/12/2027 par Claire D.</span></td><td class="pr-ra"><div class="ra"></div></td></tr>')
a = rep(a, LIG_DEP, ret)
a = titre(a, 'Postes reconnus · poste retiré, établissement d’un cabinet'); a = marques_css(a)
ecrire('images-module-2c', NOM2 + '-apres', a)
liens('E416', [
 {"page": NOM2, "libelle": "Annuler", "cible": "depart"},
 {"page": NOM2, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM2, "libelle": "Confirmer", "cible": "2c:" + NOM2 + "-apres"},
])

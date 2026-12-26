import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20j')
from lib import *
DEP = 'images-module-1d/images-module-24-E24.9-conditions-generales-abonnement.html'
NOM = 'N24.9-apercu-pdf-version-conditions-generales'
s = nettoie(lire(DEP))
b = corps_sans_bande(s)
# texte des conditions, repris de la page
etapes = re.search(r'<section class="legal__bloc" id="etapes">.*?(<ol>.*?</ol>)', b, re.S).group(1)
comptes = re.search(r'<section class="legal__bloc" id="compte">.*?(<p>.*?</p>)</section>', b, re.S).group(1)
donnees = re.search(r'<section class="legal__bloc" id="donnees">.*?(<p>.*?</p>)</section>', b, re.S).group(1)
abo = re.search(r'<section class="legal__bloc" id="abonnement"><h2[^>]*>.*?</h2>(.*?)</section>', b, re.S).group(1)
abo = ''.join(re.findall(r'<p>.*?</p>', abo, re.S)[:2])
paps = ('<div class="p24-papier"><div class="ent"><div><b>PILIQI</b><br/>Conditions générales d’utilisation</div><div><h2>Version du 03/12/2027</h2><p>En vigueur · remplace la version du 01/09/2027</p></div></div>'
  '<h3>Les étapes du contrat</h3>' + etapes + '<h3>Les comptes de l’équipe</h3>' + comptes + '<h3>Les données</h3>' + donnees + '<h3>L’abonnement</h3>' + abo +
  '<div class="pied"><span>Conditions générales d’utilisation de PILIQI · version du 03/12/2027</span><span>Page 1 sur 4</span></div></div>')
dl = svg('<path d="M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3"></path>', 18)
pied = '<a class="bouton bouton--secondaire" href="#">Fermer</a><a class="bouton bouton--principal" href="#">' + dl + ' Télécharger le PDF</a>'
s = fenetre(s, 'doc', 'Aperçu du PDF', 'Conditions générales d’utilisation · version du 03/12/2027', paps, None, None, grande=True, pied=pied)
s = rep(s, '.p24-papier{', '.p24-papier ol{margin:0 0 6px;padding-left:20px}\n.p24-papier li{margin:0 0 3px}\n.p24-papier .pied{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:16px;padding-top:8px;border-top:1px solid #c9ced8;color:#4b5565;font-size:12px}\n.p24-papier{') if '.p24-papier .pied' not in s else s
s = titre(s, 'Aperçu du PDF des conditions générales')
s = marques_css(s)
s = bande(s, [
 NOUV + 'Aperçu du PDF d’une version des conditions générales : « Télécharger (PDF) » ouvre, par-dessus la page, la version du 03/12/2027 en lecture, avec « Fermer » et « Télécharger le PDF » (comptes-et-equipe.md l. 22 ; abonnements-formules.md l. 53).',
 '<b>Ajout</b> · la première page du PDF montre le texte de la version, sa date et le début de la partie « Abonnement », qui dit formules et prix HT, forfait, factures au-delà, paiement à l’année d’avance et non remboursé, date d’effet de chaque hausse, baisse et résiliation (abonnements-formules.md l. 53).',
])
ecrire('images-module-24', NOM, s)
liens('E146', [
 {"page": NOM, "libelle": "Fermer", "cible": "depart"},
 {"page": NOM, "libelle": "Télécharger le PDF", "cible": "affichage"},
])

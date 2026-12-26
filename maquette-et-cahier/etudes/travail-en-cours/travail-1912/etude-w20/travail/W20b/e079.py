import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20b')
from lib import *
e=ecran('E079'); d=e['depart']; nomp=e['page_nouvelle']
R='equipe-du-cabinet.md l. 51'
MODEL='images-module-26b/N26.22-revue-annuelle-vigilance-dossier.html'
p=Page(d['chemin'])
p.titre('Revue annuelle de la vigilance · dossier 0427')
p.retirer_pop().nettoyer().css_marque()
p.css_manquant(MODEL,'w20b-css-revue')
raw=lire(MODEL)
fen=re.search(r'<div class="voile voile--centre">(<section class="fenetre".*?</section>)</div>',raw,re.S).group(1)
p.voile(fen)
p.bande([
 li_nouveau('Revue annuelle de la vigilance d’un dossier du cabinet','fenêtre ouverte par « Ouvrir » sur la ligne « 1 vigilance à revoir » de l’accueil, pour le dossier 0427 · SAS Atelier Morel',R),
 li_ajout('la vigilance d’un dossier se revoit ; chaque revue date la suivante, selon le délai de revue du niveau de risque que le cabinet a fixé, sans délai proposé par PILIQI',R),
 li_ajout('la revue porte la décision de garder ou non la mission ; pour une personne politiquement exposée ou un pays listé, garder demande en plus l’accord du responsable du dispositif ou du propriétaire','equipe-du-cabinet.md l. 30'),
 li_ajout('la vigilance ne se lit que par son signataire, le responsable du dispositif et le propriétaire : Claire D. est le signataire du dossier 0427 et le propriétaire','equipe-du-cabinet.md l. 49'),
])
p.ecrire(e['dossier'],nomp)
lien(nomp,'Fermer','depart'); lien(nomp,'Annuler','depart')
lien(nomp,'Enregistrer la revue','26b:N26.22-revue-annuelle-vigilance-dossier-apres')
lien(nomp,'Garder la mission','affichage'); lien(nomp,'Ne pas garder la mission','affichage')
sauver_liens('e079')
print(nomp)

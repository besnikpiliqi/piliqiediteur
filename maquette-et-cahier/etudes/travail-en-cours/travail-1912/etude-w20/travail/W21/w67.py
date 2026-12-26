import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W21")
from h import *
CSS='''
.plaq-grille{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:22px;align-items:start}
@media (max-width:800px){.plaq-grille{grid-template-columns:minmax(0,1fr)}}
.plaq-col{display:grid;gap:14px;min-width:0}
.plaq-titre{margin:0;font-size:14px;line-height:20px;font-weight:650;color:var(--tx)}
.plaq-sections{margin:0;padding:0;list-style:none;display:grid;gap:6px;counter-reset:plaq}
.plaq-sections li{display:flex;gap:10px;align-items:baseline;padding:8px 12px;border-radius:10px;background:var(--m1-fond-doux);font-size:14px;line-height:20px;color:var(--tx);counter-increment:plaq}
.plaq-sections li::before{content:counter(plaq);flex:none;width:22px;height:22px;border-radius:50%;display:inline-grid;place-items:center;font-size:12px;font-weight:600;background:var(--m1-fond-gris);color:var(--tx)}
.plaq-sections small{display:block;font-size:12.5px;line-height:17px;color:var(--tx2)}
.plaq-cases{display:grid;gap:12px}
.plaq-texte{min-height:96px}
.plaq-apercu{display:grid;gap:12px;justify-items:center;min-width:0}
.plaq-page{position:relative;aspect-ratio:210/297;width:min(100%,280px);display:flex;flex-direction:column;justify-content:space-between;padding:22px 20px;box-sizing:border-box;border-radius:6px;background:#FFFFFF;color:#111827;box-shadow:0 0 0 1px rgba(17,24,39,.18),0 10px 24px -14px rgba(17,24,39,.35)}
.plaq-page__logo{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:10px;background:#075985;color:#FFFFFF;font:700 15px/1 var(--f-b)}
.plaq-page__cabinet{display:flex;align-items:center;gap:10px;font:650 13px/18px var(--f-b);color:#111827}
.plaq-page__titre{font:700 18px/24px var(--f-d);color:#111827;margin:0}
.plaq-page__sous{margin:4px 0 0;font:400 12.5px/17px var(--f-b);color:#374151}
.plaq-page__projet{align-self:flex-start;padding:2px 10px;border-radius:999px;background:#FFFBEB;color:#92400E;box-shadow:inset 0 0 0 1.5px #B45309;font:700 12px/18px var(--f-b);letter-spacing:.04em;text-transform:uppercase}
.plaq-nav{display:flex;align-items:center;gap:10px;font-size:13.5px;color:var(--tx2)}
.plaq-note{margin:0;font-size:13px;line-height:19px;color:var(--tx2);justify-self:start}
.plaq-fin{display:flex;flex-wrap:wrap;gap:10px;justify-content:flex-end}
'''
CHEV_G='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15.75 19.5 8.25 12l7.5-7.5"/></svg>'
CHEV_D='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m8.25 4.5 7.5 7.5-7.5 7.5"/></svg>'
CHECK='<svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m4.5 12.75 6 6 9-13.5"/></svg>'
SECTIONS=('<ol class="plaq-sections"><li><span>Couverture</span></li><li><span>Sommaire</span></li><li><span>Attestation de l’expert-comptable</span></li><li><span>Comptes annuels<small>Bilan, compte de résultat, annexe</small></span></li></ol>')
def case(i,txt,coche,suite=''):
    return '<div><label class="case13" for="%s"><input type="checkbox" id="%s" name="%s"%s><span>%s</span></label>%s</div>'%(i,i,i,' checked' if coche else '',txt,suite)
R='production-comptable-du-cabinet.md'
# ============ W21-6
dos='images-module-17/'
nom6='N17.3-fenetre-composer-la-plaquette'
s=lire(dos+'N17.3-livrables-composer-et-attestation')
j=s.rfind('</style>')
i=s.index('<span class="fenetre__icone">',j) if '<span class="fenetre__icone">' in s[j:] else -1
f=lire('images-module-16/N16.7-fenetre-ajouter-subdivision-plan-standard'); jf=f.rfind('</style>')
k=f.index('<span class="fenetre__icone">',jf); ICONE=f[k:f.index('</span>',k)+7]
k=f.index('<button aria-label="Fermer"',jf); FERMER=f[k:f.index('</button>',k)+9]
comm='L’exercice 2027 est marqué par la hausse des commandes d’agencement et l’achat d’une seconde plaqueuse de chants. La trésorerie reste saine ; l’amortissement de ce matériel est à prévoir au plus tard, début 2028.'
assert len(comm)==212,len(comm)
gauche=('<div class="plaq-col"><h3 class="plaq-titre">Sections de la plaquette</h3>'+SECTIONS+'<div class="plaq-cases">'
 +case('plaq-detail','Détail du bilan et du compte de résultat avec l’exercice précédent',True)
 +case('plaq-sig','Soldes intermédiaires de gestion',True)
 +case('plaq-comm','Page de commentaires du cabinet',True,'<div class="champ" style="margin-top:10px"><label class="champ__libelle" for="commentaires">Commentaires du cabinet</label><textarea class="champ__saisie plaq-texte" id="commentaires" name="commentaires" rows="5" maxlength="4000">'+comm+'</textarea><p class="champ__aide">212 / 4 000</p></div>')
 +'</div><p class="plaq-note">Cochées d’office par le modèle du cabinet.</p></div>')
droite=('<div class="plaq-col"><h3 class="plaq-titre">Aperçu</h3><div class="plaq-apercu"><div class="plaq-page" role="img" aria-label="Couverture de la plaquette, page 1">'
 '<div class="plaq-page__cabinet"><span class="plaq-page__logo" aria-hidden="true">CE</span><span>Cabinet Exemple</span></div>'
 '<div><p class="plaq-page__titre">SAS Atelier Morel</p><p class="plaq-page__sous">Comptes annuels 2027</p></div><span class="plaq-page__projet">Projet</span></div>'
 '<div class="plaq-nav"><button type="button" class="bouton bouton--secondaire bouton--petit" aria-label="Page précédente" disabled aria-disabled="true">'+CHEV_G+'</button><span>Page 1 sur 14</span><button type="button" class="bouton bouton--secondaire bouton--petit" aria-label="Page suivante">'+CHEV_D+'</button></div></div>'
 '<p class="plaq-note">Aucune section ne saisit ni ne change un montant : toutes lisent les comptes arrêtés.</p><p class="plaq-note">Chaque page porte « Projet » tant que l’attestation n’est pas signée.</p></div>')
fen=('<div class="voile voile--centre voile--grande"><section class="fenetre fenetre--grande" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre"><div class="fenetre__tete">'+ICONE+'<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Composer la plaquette · exercice 2027</h2><p class="fenetre__sous-titre">SAS Atelier Morel · dossier 0427</p></div>'+FERMER+'</div>'
 '<div class="fenetre__corps"><div class="plaq-grille">'+gauche+droite+'</div></div>'
 '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+CHECK+'Enregistrer la composition</a></div></section></div>')
a=s.index('</main></div>',j)+len('</main></div>')
s=s[:a]+fen+s[a:]
s=avec_css(s,CSS)
s=titre(s,'Composer la plaquette · PILIQI')
s=sans_marques(s)
s=vide_liste(s,''.join([
 nouveau_li('Composer la plaquette','fenêtre ouverte du bouton « Composer » des livrables de l’exercice 2027, par le signataire du dossier : à gauche les sections, à droite l’aperçu page par page','%s l. 37'%R),
 ajout_li('les sections toujours présentes (couverture, sommaire, attestation de l’expert-comptable, comptes annuels) sans case, puis, cochées ou non, le détail avec l’exercice précédent, les soldes intermédiaires de gestion et une page de commentaires du cabinet, de 4 000 caractères au plus ; le modèle du cabinet les coche d’office','%s l. 37'%R),
 ajout_li('aucune section ne saisit ni ne change un montant : toutes lisent les comptes arrêtés ; chaque page porte « Projet » tant que l’attestation n’est pas signée','%s l. 37'%R),
 ajout_li('la composition porte son jeton et s’inscrit à l’historique du dossier ; le collaborateur comptable, le chef de mission et le signataire la composent','%s l. 37'%R),
 '<li><b>Données fixes</b> · le commentaire du cabinet (212 caractères), le nombre de 14 pages et la vignette de couverture sont inventés ; les soldes intermédiaires de gestion se calculent au lot qui les code (production-comptable-du-cabinet.md l. 37).</li>']))
open(EC+dos+nom6+'.html','w',encoding='utf-8').write(s)
liens_ajoute('W21',[
 {"page":nom6,"libelle":"Détail du bilan et du compte de résultat avec l’exercice précédent","cible":"affichage"},
 {"page":nom6,"libelle":"Soldes intermédiaires de gestion","cible":"affichage"},
 {"page":nom6,"libelle":"Page de commentaires du cabinet","cible":"affichage"},
 {"page":nom6,"libelle":"Commentaires du cabinet","cible":"affichage"},
 {"page":nom6,"libelle":"Page précédente","cible":"affichage"},{"page":nom6,"libelle":"Page suivante","cible":"affichage"},
 {"page":nom6,"libelle":"Enregistrer la composition","cible":"17:N17.3-livrables-composer-et-attestation"}])
# ============ W21-7
d6='images-module-16/'
nom7='N16.7-modele-de-la-plaquette'
s=lire(d6+'N16.7-plan-standard-du-cabinet')
a=s.index('<main class="main" id="main">',s.rfind('</style>')); b=s.index('</main>',a)+len('</main>')
main0=s[a:b]
tete=main0[:main0.index('</header>')+len('</header>')]
tete=rep(tete,'<h1 class="titre-nu">Plan standard du cabinet</h1>','<h1 class="titre-nu">Modèle de la plaquette</h1>')
onglets='<div class="bloc-onglets13"><div class="filtres"><button type="button" class="filtre">Plan standard</button><button type="button" class="filtre filtre--actif">Modèle de la plaquette</button></div></div>'
def main7(bandeau):
    couv=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Couverture</h2></div><div class="plaq-grille"><div class="plaq-col">'
     '<div class="champ"><label class="champ__libelle" for="nom-cabinet">Nom du cabinet</label><input class="champ__saisie" id="nom-cabinet" name="nom-cabinet" type="text" value="Cabinet Exemple" autocomplete="off"></div>'
     '<div class="lectures"><div class="lecture"><span class="lecture__libelle">Logo</span><span class="lecture__valeur"><span class="plaq-logo-lecture"><span class="plaq-page__logo" aria-hidden="true">CE</span> celui de vos documents de vente</span></span></div></div></div>'
     '<div class="plaq-apercu"><div class="plaq-page" role="img" aria-label="Aperçu de la couverture"><div class="plaq-page__cabinet"><span class="plaq-page__logo" aria-hidden="true">CE</span><span>Cabinet Exemple</span></div><div><p class="plaq-page__titre">Nom de la société</p><p class="plaq-page__sous">Comptes annuels</p></div><span></span></div></div></div></section>')
    sec=('<section class="carte"><div class="carte__tete"><h2 class="carte__titre">Sections</h2></div><div class="plaq-col"><p class="plaq-note">Ces quatre sections sont toujours dans la plaquette.</p>'+SECTIONS+'<div class="plaq-cases">'
     +case('plaq-detail','Détail du bilan et du compte de résultat avec l’exercice précédent',True)
     +case('plaq-sig','Soldes intermédiaires de gestion',True)
     +case('plaq-comm','Page de commentaires du cabinet',False)+'</div></div></section>')
    return (tete+onglets+bandeau+'<section class="carte"><p class="plan-chapeau">Le modèle donne la couverture de la plaquette et les sections cochées d’office ; chaque dossier les change à la composition. Seul le propriétaire du cabinet le règle.</p></section>'
     +couv+sec+'<div class="plaq-fin"><button type="button" class="bouton bouton--principal">'+CHECK+'Enregistrer le modèle</button></div></div></main>')
# main0 commence par <main ...><div class="page-m1"> : tete contient ce début
s7=s[:a]+main7('')+s[b:]
s7=avec_css(s7,CSS+'.plaq-logo-lecture{display:inline-flex;align-items:center;gap:10px}\n')
s7=titre(s7,'Modèle de la plaquette · PILIQI')
s7=sans_marques(s7)
bande7=lambda l: ''.join(l)
s7=vide_liste(s7,bande7([
 nouveau_li('Modèle de la plaquette','la page des méthodes du cabinet où son propriétaire règle la couverture de la plaquette et les sections cochées d’office, que chaque dossier change à la composition','%s l. 37 ; equipe-du-cabinet.md l. 52'%R),
 ajout_li('la rangée d’onglets « Plan standard » et « Modèle de la plaquette », pour le propriétaire seul','equipe-du-cabinet.md l. 52'),
 ajout_li('bloc « Couverture » : nom du cabinet, logo de ses documents de vente, en initiales, et aperçu de la couverture ; bloc « Sections » : les quatre sections toujours présentes sans case, puis les trois cases (détail avec l’exercice précédent et soldes intermédiaires de gestion cochées, page de commentaires non cochée)','%s l. 37'%R),
 '<li><b>Données fixes</b> · le nom « Cabinet Exemple » et les initiales « CE » du logo sont ceux des pages du cabinet ; l’aperçu de la couverture est inventé.</li>']))
open(EC+d6+nom7+'.html','w',encoding='utf-8').write(s7)
# après
sa=s[:a]+main7(ok:='<div class="alerte alerte--ok" role="status">'+OK+'<div class="alerte__texte"><p>Modèle enregistré.</p></div></div>')+s[b:]
sa=avec_css(sa,CSS+'.plaq-logo-lecture{display:inline-flex;align-items:center;gap:10px}\n')
sa=titre(sa,'Modèle de la plaquette · enregistré · PILIQI'); sa=sans_marques(sa)
sa=vide_liste(sa,''.join([nouveau_li('Modèle de la plaquette · enregistré','le modèle est enregistré : un bandeau dit « Modèle enregistré. », la page est la même','%s l. 37 ; equipe-du-cabinet.md l. 52'%R),
 ajout_li('le modèle donne la couverture et les sections cochées d’office aux compositions suivantes ; les plaquettes déjà composées ne changent pas','%s l. 37'%R)]))
open(EC+d6+nom7+'-apres.html','w',encoding='utf-8').write(sa)
liens_ajoute('W21',[
 {"page":nom7,"libelle":"Plan standard","cible":"16:N16.7-plan-standard-du-cabinet"},
 {"page":nom7,"libelle":"Modèle de la plaquette","cible":"affichage"},
 {"page":nom7,"libelle":"Nom du cabinet","cible":"affichage"},
 {"page":nom7,"libelle":"Détail du bilan et du compte de résultat avec l’exercice précédent","cible":"affichage"},
 {"page":nom7,"libelle":"Soldes intermédiaires de gestion","cible":"affichage"},
 {"page":nom7,"libelle":"Page de commentaires du cabinet","cible":"affichage"},
 {"page":nom7,"libelle":"Enregistrer le modèle","cible":"16:"+nom7+"-apres"},
 {"page":"N16.7-plan-standard-du-cabinet","libelle":"Modèle de la plaquette","cible":"16:N16.7-modele-de-la-plaquette"},
 {"page":"N11.4-grand-livre","libelle":"Plan de comptes","cible":"11:N11.4-plan-de-comptes-de-la-societe"}])
print('ok')

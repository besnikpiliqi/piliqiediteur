import sys; sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20m')
from lib import *
DEP=dep('E151'); NOM=nom('E151'); DOS=dos('E151')
RC='comptes-et-equipe.md l. 37'
def base():
    s=lire(DEP)
    s=strip_marques(s)
    s=marque_css(s)
    return s
def ligne_nouvelle():
    return ('<tr data-mdp="1" data-role="administrateur" data-s="c. lemoine   montreuil · croix-de-chavaux, paris 11e · oberkampf  " data-statut="actif" data-uuid="5e0f3a4c-1b6d-4f7e-9a21-7c3d8b2e6a90">'
     '<td class="">C. Lemoine</td><td class="num rf-auto"><span aria-label="Identifiant" class="nombre-fixe">20481376</span></td>'
     '<td class=""><span class="fi-badge info">Administrateur</span></td><td class="">Montreuil · Croix-de-Chavaux, Paris 11e · Oberkampf</td>'
     '<td class=""><span class="fi-badge success">Actif</span></td>'
     '<td class=""><span class="fi-badge warning">Mot de passe : l’identifiant</span> <span class="fi-badge warning">Jamais connecté</span></td>'
     '<td><div class="ra"><button class="fi-lk" data-a="go" data-r=\'{"v":"soc","t":"roles","x":"5e0f3a4c-1b6d-4f7e-9a21-7c3d8b2e6a90"}\' type="button">%s</button></div></td></tr>')
# --- fenêtre
def fenetre_creer(s):
    ico=icone_menu(s,'Comptes')
    corps=('<p class="fenetre__texte">PILIQI lui donne un identifiant de 8 chiffres, qui est aussi son premier mot de passe : remettez-le en main propre.</p>'
     '<div class="champ"><label class="champ__libelle" for="champ-nom-admin">Nom complet</label><input autocomplete="off" class="champ__saisie" id="champ-nom-admin" maxlength="255" name="nom" type="text" value="C. Lemoine"></div>'
     '<fieldset class="choix-motif"><legend class="champ__libelle">Accès</legend>'
     '<label class="choix-motif__option"><input name="acces" type="radio" value="tous"><span>Tous les établissements, présents et futurs</span></label>'
     '<label class="choix-motif__option"><input checked name="acces" type="radio" value="selection"><span>Une sélection d’établissements</span></label></fieldset>'
     '<fieldset class="choix-motif"><legend class="champ__libelle">Établissements de la sélection</legend>'
     '<label class="choix-motif__option"><input name="etabs" type="checkbox" value="MTR" checked><span>Montreuil · Croix-de-Chavaux</span></label>'
     '<label class="choix-motif__option"><input name="etabs" type="checkbox" value="PAR" checked><span>Paris 11e · Oberkampf</span></label>'
     '<label class="choix-motif__option"><input name="etabs" type="checkbox" value="VIN"><span>Vincennes · Château</span></label></fieldset>')
    return ('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone">%s</span>'
     '<div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Créer un administrateur</h2><p class="fenetre__sous-titre">Accès à la société</p></div>'
     '<button aria-label="Fermer" class="bouton-fermer" type="button">%s</button></div><div class="fenetre__corps">%s</div>'
     '<div class="fenetre__pied"><button class="bouton bouton--secondaire" type="button">Annuler</button><button class="bouton bouton--principal" type="button">Créer l’administrateur</button></div></section></div>')%(ico,ICO_X,corps)
# fenêtre
s=base()
s=titre(s,'Créer un administrateur · PILIQI')
s=inerter(s)
s=poser_voile(s,fenetre_creer(s))
s=bande(s,[nouveau('Créer un administrateur','fenêtre ouverte par « Créer un administrateur » de la page « Comptes » : le nom complet et l’accès, à tous les établissements ou à une sélection, avant que PILIQI donne son identifiant à 8 chiffres',RC),
  ajout('seul le propriétaire crée un administrateur et choisit son accès, à tous les établissements, présents et futurs, ou à une sélection d’établissements ; il coche ensuite ses autorisations depuis sa fiche ('+RC+').'),
  ajout('l’identifiant de 8 chiffres est aussi le premier mot de passe, remis en main propre : le compte le garde pour une seule connexion (connexion-et-securite.md l. 68 et l. 70).')])
ecrire(DOS,NOM,s)
lien(NOM,'Fermer','depart'); lien(NOM,'Annuler','depart')
lien(NOM,'Créer l’administrateur','21:'+NOM+'-apres')
# après
a=base()
a=titre(a,'Administrateur créé · PILIQI')
a=rempl(a,'SAS Mobile Express · 9 comptes','SAS Mobile Express · 10 comptes')
a=rempl(a,'Affichage de 1 à 9 sur 9 résultats','Affichage de 1 à 10 sur 10 résultats')
ic=re.search(r'<button class="fi-lk"[^>]*>(<svg(?:(?!</svg>).)*</svg>Fiche)</button>',a,re.S).group(1)
rep=ligne_nouvelle()%ic
i=a.index('<tr data-mdp="0" data-role="observateur" data-s="e. caron')
a=a[:i]+rep+a[i:]
a=flash_dans_main(a,flash('Administrateur C. Lemoine créé.','Son identifiant est 20481376 ; c’est aussi son premier mot de passe, à lui remettre en main propre.'))
a=bande(a,[nouveau('Administrateur créé','la liste « Comptes » après « Créer l’administrateur » : la ligne de C. Lemoine, administrateur d’une sélection d’établissements, et le compte de dix comptes',RC),
  ajout('le bandeau donne son identifiant, aussi son premier mot de passe, à remettre en main propre ; la ligne dit « Mot de passe : l’identifiant » et « Jamais connecté », comme pour tout compte créé (connexion-et-securite.md l. 68 et l. 71).'),
  ajout('le propriétaire coche ensuite ses autorisations depuis sa fiche ('+RC+').')])
ecrire(DOS,NOM+'-apres',a)
lien(NOM+'-apres','Fiche','04:E4.13-101-comptes-portee-et-autorisations-de-societe')
sauver_liens()
print('ok')

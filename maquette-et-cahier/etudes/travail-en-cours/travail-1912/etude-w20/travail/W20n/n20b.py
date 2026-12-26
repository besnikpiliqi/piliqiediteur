import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20n')
from lib import *
DOS='images-module-20'
CAT='catalogue.md'
PTA='prix-et-tva-des-achats.md'
CHT='charges-et-tva.md'

def e175():
    NOM='N20.8-fenetre-noter-paiement-facture-achat'
    DEP='images-module-20/F20.8-E5.6-fiche-achat-bandeau-comptable.html'
    corps=('<div class="p20-ligne2"><div><span>Facture d’achat</span><b>ACH-MTR-2027-000088</b></div><div><span>Fournisseur</span><b>Mobilteile Großhandel GmbH</b></div><div><span>Restant à payer</span><b>864,76 €</b></div></div>'
      '<div class="champ"><label class="champ__libelle" for="np-date">Date du paiement</label><input class="champ__saisie" id="np-date" name="np-date" type="text" value="03/12/2027"/></div>'
      '<div class="champ"><label class="champ__libelle" for="np-mode">Mode</label><select class="champ__saisie champ__saisie--liste" id="np-mode" name="np-mode"><option selected="">Virement</option><option>Prélèvement</option><option>Chèque</option><option>Carte bancaire</option></select></div>'
      '<p class="p20-gris">Le paiement se note sans écriture ni lettrage : la facture est dite payée et sort des achats à payer, mais reste proposée à la banque. Il se retire tant qu’aucune opération de banque ne l’a confirmé. La pièce et ses montants ne changent pas.</p>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Noter le paiement</a>'
    v=('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone"></span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Noter le paiement</h2><p class="fenetre__sous-titre">Facture d’achat ACH-MTR-2027-000088</p></div><button aria-label="Fermer" class="bouton-fermer" type="button"></button></div><div class="fenetre__corps" style="display:grid;gap:14px">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
    s=nouvelle(DEP,'Fenêtre noter le paiement d’une facture d’achat'); s=nettoie(s); s=marques(s)
    s=pose_voile(s,v)
    s=bande(s,[nouveau('Noter le paiement d’une facture d’achat','la fenêtre qui s’ouvre depuis « Noter le paiement » : la date et le mode du paiement (virement, prélèvement, chèque ou carte, jamais espèces) (%s l. 22)'%PTA)+'.',
      '<b>Ajout</b> · « Noter le paiement » se fait par qui peut valider une facture d’achat dans l’établissement ; il dit la facture payée sans écriture ni lettrage, la sort des achats à payer et se retire tant qu’aucune opération de banque ne l’a confirmé (%s l. 22).'%PTA,
      '<b>Ajout</b> · le geste porte un jeton unique, lié à son contenu, et s’inscrit au journal d’audit (demandes-repetees.md l. 33).'])
    print(ecrire(DOS,NOM,s))
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Noter le paiement','20:'+NOM+'-apres'),('Date du paiement','affichage'),('Mode','affichage'))
    # après
    s=nouvelle(DEP,'Facture d’achat payée, paiement noté'); s=nettoie(s); s=marques(s)
    s=une(s,'<dt>Statut</dt><dd><span class="fi-badge success">Validée</span></dd>','<dt>Statut</dt><dd><span class="fi-badge success">Validée</span> <span class="fi-badge success">Payée le 03/12/2027</span></dd>')
    s=une(s,'<dt>Validée le</dt><dd>15/11/2027</dd></div>','<dt>Validée le</dt><dd>15/11/2027</dd></div><div><dt>Paiement noté</dt><dd>Virement du 03/12/2027, noté par H. Perrin · en attente de la banque</dd></div>')
    s=pose_flash_apres(s,'<main class="main" id="main">','Paiement noté','La facture ACH-MTR-2027-000088 est payée : elle sort des achats à payer et reste proposée à la banque. Le paiement est inscrit au journal d’audit.')
    s=re_une(s,r'<div style="display:inline-block"><button class="fi-btn gray"[^>]*>(?:(?!</button>).)*?Noter le paiement</button></div>','')
    s=bande(s,[nouveau('Facture d’achat après « Noter le paiement »','la facture dite payée, le paiement noté en attente de la banque, « Noter le paiement » retiré des gestes (%s l. 22)'%PTA)+'.'])
    print(ecrire(DOS,NOM+'-apres',s))

def e329():
    NOM='N20.4-page-modifier-fournisseur-etablissement'
    DEP='images-module-1d/images-module-20-E20.4-fiche-fournisseur-de-l-etablissement-contact.html'
    def f(lib,val,fac=False,full=False,aide=''):
        return '<label class="fi-fld%s"><span class="lb">%s%s</span><span class="fi-in"><input autocomplete="off" maxlength="255" value="%s"/></span>%s</label>'%(' full' if full else '',lib,' <span class="p20-gris">facultatif</span>' if fac else '',val,('<span class="hp">%s</span>'%aide) if aide else '')
    pays='<label class="fi-fld"><span class="lb">Pays ou territoire</span><span class="fi-in"><select><option>France métropolitaine</option><option>Guadeloupe</option><option>Martinique</option><option>Guyane</option><option>La Réunion</option><option>Mayotte</option><option>Saint-Martin</option><option>Saint-Barthélemy</option><option>Saint-Pierre-et-Miquelon</option><option>Monaco</option><option selected="">Allemagne (DE)</option><option>Belgique (BE)</option><option>Espagne (ES)</option><option>Italie (IT)</option><option>Pays-Bas (NL)</option></select></span><span class="hp">Hors de France ou à Monaco : le n° de TVA ou un autre identifiant, sans SIREN.</span></label>'
    form=('<main class="main" id="main"><header class="fi-hd"><div class="tt"><nav class="fi-bc"><button type="button">Fournisseurs</button><span>Mobilteile Großhandel GmbH</span></nav><h1>Modifier le fournisseur</h1></div></header><div class="fi-stack"><form class="fi-form pg-stack" novalidate=""><section class="fi-sec nohd"><div class="sb"><div class="fi-grid full" style="--cols:2">'
      +f('Nom<sup>*</sup>','Mobilteile Großhandel GmbH',full=True)+pays+f('N° TVA','DE812345674')
      +f('Adresse','Hauptstraße 12',full=True)+f('Complément d’adresse','',full=True)+f('Code postal','80331')+f('Ville','München')
      +f('Téléphone','')+f('E-mail','factures@mobilteilegros.example')
      +'</div><div class="fi-grid full" style="--cols:2">'+f('Contact','Nadia Weber',True,aide='100 caractères au plus.')+f('Fonction','Responsable commerciale',True,aide='100 caractères au plus.')+'</div></div></section>'
      '<div class="pg-btns"><button class="fi-btn" type="button">Enregistrer</button><button class="fi-btn gray" type="button">Annuler</button></div></form></div></main>')
    s=nouvelle(DEP,'Modifier le fournisseur de l’établissement'); s=nettoie(s); s=marques(s)
    s=remplace_main(s,form)
    s=bande(s,[nouveau('Page « Modifier le fournisseur » de l’établissement','la page qui s’ouvre depuis « Modifier » sur la fiche d’un fournisseur, avec les champs de la création préremplis ; la fiche sert à toute la société (%s l. 85)'%CAT)+'.',
      '<b>Ajout</b> · modifier une fiche exige « Fournisseurs : modifier » et « Fournisseurs : voir » ; le compte bancaire et les documents ne se lisent ni ne s’écrivent dans un établissement (%s l. 86 et l. 102).'%CAT,
      '<b>Ajout</b> · hors de France, le fournisseur a son n° de TVA ou un autre identifiant, sans SIREN (%s l. 92).'%CAT,
      '<b>Ajout</b> · la modification s’inscrit au journal d’audit (%s l. 85).'%CAT])
    print(ecrire(DOS,NOM,s))
    liens(NOM,('Enregistrer','20:E20.4-fiche-fournisseur-de-l-etablissement-contact'),('Annuler','depart'),('Fournisseurs','20:E20.4-fiche-fournisseur-de-l-etablissement-contact'))

def e330():
    NOM='N20.6-fenetre-corriger-charge-validee-motif-obligatoir'
    DEP='images-module-1d/images-module-20-E20.6-charges-lecture-d-une-piece-illisible-corriger.html'
    corps=('<p>La charge « Restaurant Le Comptoir » (pièce du 02/12/2027, 48,60 € TTC) est validée : elle ne change jamais. La correction crée une extourne et une charge nouvelle, liées à elle et que la société voit, toutes deux au mois de TVA de la charge (décembre 2027), ou au mois en cours quand celui de la charge est déjà déclaré.</p>'
      '<div class="champ"><label class="champ__libelle" for="co-motif">Motif <span class="champ__facultatif">obligatoire</span></label><textarea class="champ__saisie" id="co-motif" name="co-motif" rows="3">La pièce déposée est illisible : la charge nouvelle porte la photo nette du ticket.</textarea><p class="champ__aide">Il est inscrit au journal d’audit de la société.</p></div>')
    pied='<a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">Corriger</a>'
    v=('<div class="voile voile--centre"><section aria-labelledby="titre-fenetre" aria-modal="true" class="fenetre" role="dialog"><div class="fenetre__tete"><span class="fenetre__icone"></span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Corriger avec un motif</h2><p class="fenetre__sous-titre">Restaurant Le Comptoir · 02/12/2027 · Montreuil · Croix-de-Chavaux</p></div><button aria-label="Fermer" class="bouton-fermer" type="button"></button></div><div class="fenetre__corps" style="display:grid;gap:14px">'+corps+'</div><div class="fenetre__pied">'+pied+'</div></section></div>')
    s=nouvelle(DEP,'Fenêtre corriger une charge validée'); s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    s=pose_voile(s,v)
    s=bande(s,[nouveau('Corriger une charge validée','la fenêtre qui s’ouvre depuis « Corriger » : motif obligatoire, puis une extourne et une charge nouvelle, liées à la charge d’origine (%s l. 46)'%CHT)+'.',
      '<b>Ajout</b> · le motif est obligatoire et s’inscrit au journal d’audit ; « Corriger » se fait par qui valide les charges (%s l. 46).'%CHT])
    print(ecrire(DOS,NOM,s))
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Corriger','20:'+NOM+'-apres'),('Motif','affichage'))
    # après
    s=nouvelle(DEP,'Charge corrigée'); s=nettoie(s); s=marques(s)
    s=retire_bloc(s,'<div class="voile voile--centre">')
    s=pose_flash_apres(s,'<main class="main" id="main">','Charge corrigée','La charge « Restaurant Le Comptoir » du 02/12/2027 est extournée et remplacée par une charge nouvelle, liées à elle, toutes deux en décembre 2027. Le motif est inscrit au journal d’audit.')
    s=bande(s,[nouveau('Charge corrigée','la liste des charges après « Corriger » avec un motif : la charge d’origine, son extourne et la charge nouvelle, liées (%s l. 46)'%CHT)+'.'])
    print(ecrire(DOS,NOM+'-apres',s))
if __name__=='__main__':
    e175(); e329(); e330()

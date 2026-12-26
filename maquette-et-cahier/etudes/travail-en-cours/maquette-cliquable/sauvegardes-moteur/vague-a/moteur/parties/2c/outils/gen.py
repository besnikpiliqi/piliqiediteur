"""Génère parties/2c/decisions.json."""
import json
inv = json.load(open('parties/2c/inventaire.json'))
CD='CD Claire D. Propriétaire du cabinet'; PRm='PR Paul R. Membre du cabinet'
regles=[
 {"cle":f"menu|{CD}|ca cabinet exemple siren","decision":"hors","cible_hors":"13:R13.5-identite-du-cabinet","raison":"nom du cabinet en tête du menu : l'identité du cabinet, partie 13 (même choix qu'en partie 03)"},
 {"cle":f"menu|{CD}|portefeuille","decision":"hors","cible_hors":"16:R16.7-journal-des-dossiers-proprietaire","raison":"portefeuille du cabinet : dessiné en partie 16 (même choix qu'en partie 03)"},
 {"cle":f"menu|{CD}|nouveau dossier","decision":"hors","cible_hors":"13:R13.3-nouveau-dossier","raison":"fenêtre « Nouveau dossier », partie 13"},
 {"cle":f"menu|{CD}|assistance de piliqi","decision":"hors","cible_hors":"25:R25.2-menu-du-cabinet-assistance-de-piliqi","raison":"menu du cabinet « Assistance de PILIQI », partie 25"},
 {"cle":f"menu|{CD}|règles fiscales veille et mises à jour","decision":"hors","cible_hors":"03:E3.4-veille-du-cabinet-versions","raison":"veille et mises à jour du cabinet, partie 03 (même compte)"},
 {"cle":f"menu|{PRm}|ca cabinet exemple siren","decision":"hors","cible_hors":"13:R13.5-identite-du-cabinet-membre","raison":"nom du cabinet : identité du cabinet vue par un membre, partie 13"},
 {"cle":f"menu|{PRm}|portefeuille","decision":"hors","cible_hors":"16:R16.7-journal-des-dossiers-membre","raison":"portefeuille du cabinet vu par un membre, partie 16"},
 {"cle":f"menu|{PRm}|règles fiscales veille et mises à jour","decision":"hors","cible_hors":"03:E3.4-veille-du-cabinet-aucune-version-a-venir","raison":"veille et mises à jour du cabinet, partie 03"},
 {"cle":"contenu|déclarer l’inscription|","decision":"page","cible":"VC4-declarer","raison":"« Déclarer l'inscription » : la fenêtre « Déclarer l'inscription à l'Ordre »"},
 {"cle":"contenu|valider|","decision":"page","cible":"VC2-verification-cabinet-verifiee","raison":"saisie du code reçu par courrier : le cabinet est vérifié (même compte)"},
 {"cle":"contenu|déposer des pièces pour l’éditeur|","decision":"hors","cible_hors":"2d:VC3-depot-de-pieces","raison":"dépôt de pièces du cabinet : dessiné en partie 2d (même compte)"},
 {"cle":"contenu|déposer l’attestation|","decision":"hors","cible_hors":"2d:VC4-attestation","raison":"dépôt de l'attestation d'inscription : dessiné en partie 2d (même compte)"},
 {"cle":"contenu|corriger|","decision":"hors","cible_hors":"2d:VC4-modifier","raison":"correction de la déclaration d'inscription : dessinée en partie 2d (même compte)"},
 {"cle":"contenu|modifier|","decision":"hors","cible_hors":"2d:VC4-modifier","raison":"modification de la déclaration d'inscription : dessinée en partie 2d (même compte)"},
 {"cle":"contenu|revérifier auprès de l’insee|","decision":"page","cible":"VS1-verification-administrateur-attente","raison":"revérification au répertoire Sirene : la page reste en attente du code, même état (aucun écran de résultat dessiné)"},
 {"cle":"fenetre|déclarer|","decision":"page","cible":"VC4-ordre-en-attente","raison":"« Déclarer » : l'inscription est déclarée, en attente de l'éditeur"},
]
els=[]
def P(page,i,lib,cible,raison,**kw):
    d={"page":page,"index":i,"libelle":lib,"decision":"page","cible":cible,"raison":raison};d.update(kw);els.append(d)
def AD(page,i,lib,ecran,raison): els.append({"page":page,"index":i,"libelle":lib,"decision":"a_dessiner","ecran":ecran,"raison":raison})
def un(page):
    return [(i,e) for i,e in enumerate(next(p for p in inv['pages'] if p['page']==page)['elements']) if e['decision']['etat']=='a_decider']
LISTE='PR1-postes-reconnus-responsable'
for p in inv['pages']:
    pg=p['page']
    if not pg.startswith('PR'): continue
    n=0
    for i,e in un(pg):
        l=e['libelle']; z=e['zone']
        if pg=='PR6-postes-reconnus-etablissement-cabinet':
            if l=='Retirer': AD(pg,i,l,"Retirer un poste, établissement d'un cabinet (fenêtre)","la fenêtre « Retirer un poste » n'est dessinée que côté société (PR4) ; un lien de contenu ne passe pas du cabinet à la société [manque pour la maquette seulement]")
            elif l.startswith('Reconnaître'): AD(pg,i,l,"Reconnaître ce navigateur, établissement d'un cabinet (fenêtre)","la fenêtre « Reconnaître ce navigateur » n'est dessinée que côté société (PR3) ; un lien de contenu ne passe pas du cabinet à la société [manque pour la maquette seulement]")
            continue
        if z=='contenu' and l=='Retirer':
            if pg.startswith('PR4-retirer-deja'):
                P(pg,i,l,'PR4-retirer-deja-retire',"« Retirer » d'un poste déjà retiré : la même alerte") if False else P(pg,i,l,'PR4-retirer',"« Retirer » le poste « Comptoir arrière » : sa fenêtre de confirmation")
            else:
                two = sum(1 for _,x in un(pg) if x['libelle']=='Retirer' and x['zone']=='contenu')>=2
                if two and n==1: P(pg,i,l,'PR4-retirer-ce-navigateur',"« Retirer » la ligne « Caisse 1 » (ce navigateur) : sa fenêtre, avec la ligne « C'est ce navigateur »")
                else: P(pg,i,l,'PR4-retirer',"« Retirer » le poste « Comptoir arrière » : sa fenêtre de confirmation")
                n+=1
        elif z=='contenu' and l.startswith('Reconnaître'):
            P(pg,i,l,'PR3-reconnaitre',"« Reconnaître ce navigateur » : la fenêtre de saisie du nom du poste")
        elif z=='fenetre' and l=='Reconnaître':
            t={'PR3-reconnaitre-refus-deja-pris':'PR3-reconnaitre-refus-deja-pris','PR3-reconnaitre-refus-long':'PR3-reconnaitre-refus-long'}.get(pg,'PR3-reconnaitre-refus-vide')
            P(pg,i,l,t,"« Reconnaître » avec le nom saisi dans cette fenêtre : %s"%("le refus « nom manquant » (le champ est vide)" if t.endswith('vide') else "le même refus, la fenêtre reste ouverte"))
        elif z=='fenetre' and l in('Fermer','Annuler'):
            P(pg,i,l,LISTE,"%s la fenêtre : la liste des postes reconnus de M. Joseph, sans fenêtre (même compte ; la liste dessinée montre « Caisse 1 » reconnu)"%l,au_plus_proche=True)
        elif z=='fenetre' and l=='Confirmer':
            if pg=='PR4-retirer-deja-retire': P(pg,i,l,pg,"« Confirmer » sur un poste déjà retiré : la même alerte, rien n'est écrit")
            else: P(pg,i,l,LISTE,"« Confirmer » le retrait : la liste des postes ; la ligne retirée n'est pas dessinée sous cette forme, la liste de M. Joseph est l'écran le plus proche",au_plus_proche=True)
json.dump({"partie":"2c","commencer":"PR1-postes-reconnus-vide","regles":regles,"elements":els},open('parties/2c/decisions.json','w'),ensure_ascii=False,indent=1)
print(len(regles),len(els))

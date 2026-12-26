"""Génère parties/1/decisions.json (règles par clé + entrées par élément)."""
import json, sys
inv = json.load(open('parties/1/inventaire.json'))
CF = 'CF C. Ferrand Propriétaire · SAS Maison Ferrand'

regles = [
 {"cle": f"menu|{CF}|les caisses", "decision": "hors", "cible_hors": "06:E6.13-caisses-de-la-societe-derniere-cloture",
  "raison": "entrée « Les caisses » du menu de la société : les caisses de la société sont dessinées en partie 06 (pour une autre société d'exemple, SAS Mobile Express)"},
 {"cle": f"menu|{CF}|prix de vente", "decision": "hors", "cible_hors": "05:E5.9-prix-de-vente",
  "raison": "entrée « Prix de vente » du menu de l'établissement : écran dessiné en partie 05 (autre établissement d'exemple)"},
 {"cle": "contenu|fermer l’établissement|", "decision": "hors", "cible_hors": "24:E24.5-fermer-un-etablissement-fenetre",
  "raison": "fenêtre « Fermer un établissement » de la Maison Ferrand, dessinée en partie 24 (coût et effet de la fermeture)"},
 {"cle": "contenu|rouvrir l’établissement|", "decision": "hors", "cible_hors": "24:E24.5-rouvrir-un-etablissement-fenetre",
  "raison": "fenêtre « Rouvrir un établissement » de la Maison Ferrand (Gustavia), dessinée en partie 24"},
 {"cle": "contenu|céder l’établissement|", "decision": "hors", "cible_hors": "19:E19.9-ceder-etablissement",
  "raison": "fenêtre « Céder l’établissement · stock et obligations », dessinée en partie 19 pour une autre société d'exemple (SAS Mobile Express)"},
 {"cle": "contenu|changer de siret|", "decision": "a_dessiner", "ecran": "Changer le SIRET d'un établissement (déménagement), contrôlé au répertoire Sirene",
  "raison": "aucune page d'aucune partie ne montre le changement de SIRET d'un établissement (la partie 24 le note aussi à dessiner)"},
 {"cle": "contenu|indiquer comme principal|", "decision": "a_dessiner", "ecran": "Indiquer un autre établissement comme principal (confirmation)",
  "raison": "aucune page ne montre ce geste ni son résultat (carte « Établissement principal » déplacée)"},
 {"cle": "contenu|créer un compte n|", "decision": "a_dessiner", "ecran": "Créer un compte dans l'établissement (rôle, identifiant, premier mot de passe)",
  "raison": "aucune page ne montre le formulaire de création d'un compte de l'établissement"},
 {"cle": "contenu|redonner l’accès|", "decision": "a_dessiner", "ecran": "Redonner l'accès à un compte de l'établissement (confirmation)",
  "raison": "aucune page ne montre ce geste du menu « ⋯ » d'un compte"},
 {"cle": "contenu|suspendre|", "decision": "a_dessiner", "ecran": "Suspendre un compte de l'établissement (confirmation)",
  "raison": "aucune page ne montre ce geste du menu « ⋯ » d'un compte"},
 {"cle": "contenu|retirer de la société|", "decision": "a_dessiner", "ecran": "Retirer un compte de la société (confirmation)",
  "raison": "aucune page ne montre ce geste du menu « ⋯ » d'un compte"},
 {"cle": "contenu|nommer responsable|", "decision": "a_dessiner", "ecran": "Nommer responsable un vendeur ou un observateur (confirmation)",
  "raison": "aucune page ne montre ce geste du menu « ⋯ » d'un compte"},
 {"cle": "contenu|réactiver|", "decision": "a_dessiner", "ecran": "Réactiver un compte suspendu (confirmation)",
  "raison": "aucune page ne montre ce geste du menu « ⋯ » d'un compte suspendu"},
 {"cle": "contenu|établissements|", "decision": "page", "cible": "A-etablissements",
  "raison": "fil d'Ariane « Établissements » : la liste des établissements ; pour L. Ferrand (C5) et S. Haddad, la même liste d'un autre compte d'exemple"},
]
els = []
def E(page, i, lib, dec, **kw):
    d = {"page": page, "index": i, "libelle": lib, "decision": dec}; d.update(kw); els.append(d)
def P(page, i, lib, cible, raison, **kw): E(page, i, lib, "page", cible=cible, raison=raison, **kw)

def un(page):
    return [ (i,e) for i,e in enumerate(next(p for p in inv['pages'] if p['page']==page)['elements']) if e['decision']['etat']=='a_decider']

# A-etablissements : Gérer (premier = Lyon)
n=0
for i,e in un('A-etablissements'):
    if e['libelle']=='Gérer':
        if n==0: P('A-etablissements',i,'Gérer','A-modification',"Gérer Lyon · Les Halles : sa fiche, dessinée pour Lyon")
        else: P('A-etablissements',i,'Gérer','A-modification',"Gérer un autre établissement : la fiche de Lyon, même écran avec d'autres données",au_plus_proche=True)
        n+=1
P('A-etablissements',26,'Créer un établissement N','A-creation-etape-1',"« Créer un établissement » : l'étape 1, Répertoire Sirene")
# création
for pg,suiv,prec in [('A-creation-etape-1','A-creation',None),('A-creation','A-creation-etape-3','A-creation-etape-1'),
                     ('A-creation-etape-3','A-creation-etape-4','A-creation'),('A-creation-guyane','A-creation',None),
                     ('A-creation-bulle','A-creation',None),('C4-refus-occasion-sans-revente','C4-refus-occasion-sans-revente','A-creation-etape-1')]:
    for i,e in un(pg):
        l=e['libelle']
        if l=='Continuer':
            if pg=='C4-refus-occasion-sans-revente':
                P(pg,i,l,suiv,"« Continuer » avec « Objets d'occasion » sans « Revente d'articles » : le refus de cette page")
            elif pg=='A-creation-guyane':
                P(pg,i,l,suiv,"« Continuer » depuis Cayenne : l'étape 2 dessinée pour la Cave Ferrand (même écran, autres données)",au_plus_proche=True)
            else:
                P(pg,i,l,suiv,"« Continuer » : l'étape suivante du parcours de création")
        elif l=='Annuler':
            P(pg,i,l,'A-etablissements',"Annuler la création : retour à la liste des établissements")
        elif l=='Retour':
            P(pg,i,l,prec,"Retour : l'étape précédente de la création")
        elif l=='Modifier':
            P(pg,i,l,'A-creation-etape-1',"Modifier l'établissement choisi : retour à l'étape 1, Répertoire Sirene")
for i,e in un('A-creation'):
    if e['libelle']=='Retour': pass
for i,e in un('A-creation-etape-4'):
    l=e['libelle']
    if l=='Modifier':
        t={27:('A-creation-etape-1',"Modifier l'établissement : étape 1"),28:('A-creation',"Modifier les activités : étape 2"),29:('A-creation-etape-3',"Modifier « Votre vente » : étape 3")}[i]
        P('A-creation-etape-4',i,l,t[0],t[1])
    elif l=='Retour': P('A-creation-etape-4',i,l,'A-creation-etape-3',"Retour : l'étape 3, Votre vente")
    elif l=='Créer l’établissement':
        P('A-creation-etape-4',i,l,'A-etablissements',"Créer l'établissement : la liste des établissements ; le nouvel établissement (Cave Ferrand) n'y est pas dessiné, même écran avec d'autres données",au_plus_proche=True)
# fiches
for pg in ['A-modification','C3-refus-activite-utilisee','A-modification-decocher-revente','A-modification-decocher-occasion','C5-refus-activites-administrateur']:
    for i,e in un(pg):
        l=e['libelle']
        if l=='Enregistrer':
            base = {'A-modification-decocher-revente':'A-modification','A-modification-decocher-occasion':'A-modification'}.get(pg,pg)
            P(pg,i,l,base,"Enregistrer le nom, le code, l'e-mail et le téléphone : on reste sur la fiche (le message de confirmation n'est pas dessiné)",**({'au_plus_proche':True} if pg=='A-modification-decocher-occasion' else {}))
        elif l=='Enregistrer les activités':
            if pg=='A-modification':
                P(pg,i,l,'A-modification-decocher-revente',"Enregistrer les activités après avoir décoché « Revente d'articles » : la fenêtre de confirmation qui liste les autorisations retirées")
            else:
                base={'A-modification-decocher-revente':'A-modification-decocher-revente'}.get(pg,pg)
                if pg=='A-modification-decocher-revente':
                    P(pg,i,l,'A-modification-decocher-revente',"Enregistrer les activités : la fenêtre de confirmation déjà ouverte sur cette page")
                elif pg=='A-modification-decocher-occasion':
                    P(pg,i,l,'A-modification-decocher-occasion',"Enregistrer les activités après avoir décoché « Objets d'occasion » : la fenêtre de confirmation de cette page")
                else:
                    P(pg,i,l,pg,"Enregistrer les activités : on reste sur la fiche, le refus de cette page reste affiché")
        elif l=='Équipe':
            if pg=='A-modification-decocher-occasion':
                P(pg,i,l,'B-equipe',"« Équipe » : l'équipe de l'établissement, dessinée (sans fenêtre) pour Lyon · Les Halles, même écran avec d'autres données",au_plus_proche=True)
            else:
                P(pg,i,l,'B-equipe',"« Équipe » : l'équipe de l'établissement de Lyon · Les Halles")
        elif l=='Fermer':
            P(pg,i,l,'A-modification' if pg!='A-modification-decocher-occasion' else 'A-modification',"Fermer la fenêtre : la fiche sans fenêtre",**({'au_plus_proche':True} if pg=='A-modification-decocher-occasion' else {}))
        elif l=='Annuler':
            P(pg,i,l,'A-modification',"Annuler : la fiche sans fenêtre",**({'au_plus_proche':True} if pg=='A-modification-decocher-occasion' else {}))
        elif l=='Décocher et retirer ces autorisations':
            P(pg,i,l,'A-modification',"Décocher et retirer : la fiche ; l'état « activité décochée » n'est pas dessiné, la fiche de Lyon est l'écran le plus proche",au_plus_proche=True)
# équipe
EQ=['B-equipe','B-autorisations-vendeur','B-autorisations-observateur','B-cocher-je-vends','C1-refus-caisse-ouverte','C2-refus-mot-de-passe','B-autorisations-vendeur-occasion']
for pg in EQ:
    n=0
    for i,e in un(pg):
        l=e['libelle']
        if l=='Rôle et autorisations':
            if pg=='B-autorisations-vendeur-occasion':
                if n==0: P(pg,i,l,'B-autorisations-vendeur-occasion',"Rôle et autorisations de T. Girard : la fenêtre de cette page")
                else: P(pg,i,l,'B-autorisations-observateur',"Rôle et autorisations d'E. Caron (observateur suspendu) : la fenêtre d'un observateur, dessinée pour A. Vidal",au_plus_proche=True)
            else:
                t=[('B-autorisations-vendeur',"Rôle et autorisations de M. Joseph, responsable : la fenêtre d'un responsable n'est pas dessinée, celle d'un vendeur est la plus proche",True),
                   ('B-autorisations-vendeur',"Rôle et autorisations de D. Roux : sa fenêtre, vendeur 17 sur 51",False),
                   ('B-autorisations-observateur',"Rôle et autorisations d'A. Vidal : sa fenêtre, observateur 8 sur 51",False)][n]
                P(pg,i,l,t[0],t[1],**({'au_plus_proche':True} if t[2] else {}))
            n+=1
        elif l=='Cocher':
            if pg=='B-cocher-je-vends':
                P(pg,i,l,'C2-refus-mot-de-passe',"« Cocher » avec un mot de passe : le seul résultat dessiné est le refus « mauvais mot de passe » ; la case cochée n'est pas dessinée")
            else:
                P(pg,i,l,'C2-refus-mot-de-passe',"« Cocher » de nouveau : le même refus « mauvais mot de passe »")
        elif l=='Revenir au modèle':
            if pg=='B-autorisations-vendeur-occasion':
                P(pg,i,l,'B-autorisations-vendeur',"Revenir au modèle Vendeur : 17 sur 51 comme le modèle, la fenêtre de D. Roux (autre exemple)",au_plus_proche=True)
            else:
                P(pg,i,l,pg,"Revenir au modèle : l'autorisation modèle est déjà celle de cette fenêtre (17 sur 51 ou 8 sur 51)")
        elif l=='Enregistrer':
            P(pg,i,l,'B-equipe',"Enregistrer les autorisations : la fenêtre se ferme sur l'équipe",**({'au_plus_proche':True} if pg=='B-autorisations-vendeur-occasion' else {}))
        elif l in('Fermer','Annuler'):
            P(pg,i,l,'B-equipe',"Fermer la fenêtre : l'équipe de l'établissement, sans fenêtre (autre société d'exemple, même écran)",au_plus_proche=True)
# interrupteur « Je vends moi-même ici » de B-equipe : ouvre la fenêtre
sw=[ (i,e) for i,e in enumerate(next(p for p in inv['pages'] if p['page']=='B-equipe')['elements']) if e['libelle']=='' and e['decision'].get('action')=='affichage']
for i,e in sw:
    P('B-equipe',i,'','B-cocher-je-vends',"l'interrupteur « Je vends moi-même ici » (décoché) ouvre la fenêtre « Cocher » avec le mot de passe, dessinée")
json.dump({"partie":"1","commencer":"A-etablissements","regles":regles,"elements":els},open('parties/1/decisions.json','w'),ensure_ascii=False,indent=1)
print(len(regles),len(els))

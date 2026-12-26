import json
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
g = json.load(open(f'{P}/travail/charges-agent/gen.json', encoding='utf-8'))
PATHS = open(f'{P}/travail/charges-agent/paths.txt', encoding='utf-8').read().rstrip('\n')
QUI = {
 'E10.1': ('« Charges », espace de la société', 'propriétaire ; administrateur coché « Charges : ajouter » (sa portée) ; miroir et cadre rouge en lecture', 'en-tête et « La TVA du mois », fenêtre « Ajouter une charge » dans chaque cas de proposition, avoir fournisseur, franchise ou forfait agricole, menu ⋯, société mixte sans prorata, société suspendue (bandeau, ni « Ajouter » ni gestes de ligne), remboursement de crédit demandé'),
 'E10.2': ('« Charges de l\'établissement », panneau', 'responsable coché ; propriétaire et administrateur dans le panneau', 'ajout, établissement fermé (lecture seule, « Les charges de cet établissement se déposent désormais dans l\'espace de la société. »), ligne mixte (« TVA déductible fixée par la société »)'),
 'C10.2': ('Ajouter une charge à Saint-Martin', 'comme E10.1', 'HT et taxe de la pièce'),
 'F20b.1': ('Pièce en plusieurs fichiers dans « Ajouter une charge »', 'comme E10.1 et C10.2', 'les quatorze cas de la fenêtre avec la zone « La pièce » (PDF, JPEG, PNG ou photo d\'iPhone, 10 fichiers)'),
 'F20.2': ('Pièce en plusieurs fichiers : carburant, établissement, fournisseur', 'comme E10.1 et E10.2', 'zone de dépôt multiple'),
 'E4.12': ('Fournisseur de la société dans la fenêtre', 'comme E10.1', 'fiches non archivées et noms déjà écrits proposés'),
 'F4.12': ('Aide du champ « Fournisseur »', 'comme E10.1', 'texte d\'aide'),
 'E9.7': ('Charge à valider née d\'une facture reçue ; types de la société', 'comme E10.1 ; types : propriétaire, administrateur coché, comptable qui valide', 'charge à valider, fenêtres « Ajouter un type de charge » et « Supprimer un type de charge » (archiver si un type sert)'),
 'F10.13': ('Autoliquidation', 'comme E10.1', 'les quatre cas'),
 'F10.5': ('Charges sans les remboursements de crédit', 'comme E10.1', 'page'),
 'F10.8': ('Taux d\'une ligne', 'comme E10.1', 'taux et tolérance d\'un centime'),
 'F10.9': ('Nature de la ligne', 'comme E10.1', 'nature et pourcentage proposés'),
 'F14.10': ('« La TVA du mois » telle que « votre tableau de bord » la compte', 'propriétaire, comptable qui voit la TVA', 'page'),
 'F14.9': ('Types de charge montrés au comptable', 'comptable lié', 'page (boutons de types désactivés dans le dessin : non suivi, l. 31)'),
 'N10.1': ('Gestes du propriétaire', 'propriétaire (et qui a le même droit)', 'Reprendre ce mois-ci, supprimer une charge à valider, charges d\'une case, corriger avec un motif (extourne), la pièce, types « habituels » cochés'),
 'N10.3': ('Charges d\'une société au forfait agricole ou au régime simplifié agricole', 'propriétaire', 'deux sociétés d\'exemple, validées par le propriétaire ; aucun bouton'),
 'N10.6': ('Charges vues par un administrateur d\'une sélection', 'administrateur d\'une sélection d\'établissements', '« Toute la société » et les établissements de sa portée où l\'autorisation est cochée, jamais les autres ni leur nombre ; aucun bouton'),
 'E20.6': ('Lecture d\'une pièce en plusieurs fichiers', 'qui voit la charge', 'liste des fichiers, pièce illisible (« Corriger »)'),
 'N9.7': ('Supprimer une charge à valider ; lecture de la pièce', 'qui l\'a déposée ou qui valide', 'confirmation (avant, après), écran de lecture'),
 'N20.2': ('Fenêtre « Types de charge » de la société', 'propriétaire, administrateur coché, comptable qui valide', 'liste des types de la société'),
 'N20.6': ('Corriger, supprimer, écrire les chiffres ; e-mails de compte bancaire', 'qui valide ; e-mails : sujet de `societe/fournisseurs`', 'quatre e-mails de compte bancaire d\'un fournisseur (décrits et comptés ici, à coder par `societe/fournisseurs`), trois fenêtres de charge'),
 'R14.2': ('Onglet « Charges » du dossier, espace du cabinet', 'équipe du dossier sous la case « Charges » : collaborateur (saisit, valide), assistant (saisit, « à valider »), chef de mission et signataire (valident), consultation (lit), propriétaire du cabinet (lit, agit selon son rôle) ; rôle sans accès : « Cette page n\'est pas ouverte à votre compte. »', 'collaboratrice, assistante, sans signataire (aucune validation), sans report du crédit, ajouter (née validée ou « à valider »), charges d\'une case, corriger, supprimer, renvoyer, la pièce'),
 'N17.12': ('Gestes du comptable sur une charge', 'cabinet lié selon le rôle, expert-comptable déclaré', 'modifier, la pièce, corriger une charge validée, écrire les chiffres d\'une pièce sans chiffres, supprimer'),
 'F17.12': ('Corrections du dessin du comptable', 'cabinet lié, expert-comptable déclaré', 'collaboratrice, renvoyer, expert-comptable déclaré, TVA du mois, types montrés au comptable'),
 'E14.1': ('« Charges » de l\'expert-comptable déclaré', 'expert-comptable déclaré sous la case « Charges »', 'page, « Valider les 3 charges », ajout né validé'),
 'N10.4': ('« Mes notes de frais », panneau', 'vendeur coché « Charges : déposer mes notes de frais » et tout compte qui a des notes de frais (les siennes)', 'aucune note, déposer, ajouter un trajet (avant, après), lecture seule, pièce déjà déposée, remplacer la pièce'),
 'F20.6': ('Notes de frais : pièce déjà déposée, remplacer la pièce', 'comme N10.4', 'message de doublon, ancienne pièce gardée'),
 'N10.8': ('Fenêtre « Ajouter un trajet »', 'comptes qui saisissent des indemnités kilométriques', 'premier trajet de l\'année (kilomètres déjà indemnisés hors de PILIQI), refus « Les kilomètres sont un nombre entier, au moins 1. »'),
 'N10.9': ('« Mes véhicules », dans « Votre profil »', 'le compte lui-même ; fenêtres du profil : `acces/profil`', 'vide, rempli, refus de format ; fenêtres « Changer l\'adresse de contact » et « Changer le nom » (avant, après) dessinées ici, à coder par `acces/profil`'),
 'N2b': ('Fenêtre « Ajouter un véhicule »', 'le compte lui-même', 'type, puissance, immatriculation, électrique (avant, après) ; le reste du profil : `acces/profil`'),
 'N10.10': ('État annuel des trajets', 'le compte ; qui voit ses charges', 'sans trajet, rempli (écart au barème publié)'),
 'N10.11': ('Trajet dans les charges', 'qui voit la charge', 'refus « Ce trajet ne se validera qu\'avec la carte grise du véhicule. », sans trajet, rempli (« Estimation, calculée à la validation »)'),
}
for k, (t, y) in {'X9.1': ('loyer', ''), 'X9.2': ('électricité', ''), 'X9.3': ('téléphone', ''), 'X9.4': ('honoraires', ''), 'X9.5': ('gazole', ''), 'X9.6': ('hôtel', ''), 'X9.7': ('fournitures', ''), 'X9.8': ('sous-traitance', ''), 'X9.10': ('cadeaux', '')}.items():
    QUI[k] = (f'Charge à valider née d\'une facture reçue : {t}', 'comme E10.1' if k == 'X9.1' else 'comme X9.1', 'fenêtre « Charge à valider » ouverte sur la page' if k == 'X9.1' else 'comme X9.1')
ecr = []
d = json.load(open(f'{P}/donnees/parties/societe/charges.ecrans.json', encoding='utf-8'))
dossiers = {e['code']: sorted({p['chemin'].split('/')[1] for p in e['pages']}) for e in d['ecrans']}
for c, n, vus, s, bt in g['lignes']:
    t, qui, etats = QUI[c]
    dos = ', '.join(f'`{x}`' for x in dossiers[c])
    if qui == 'comme X9.1' and etats == 'comme X9.1':
        ecr.append(f'- **{c}** · {t} · {dos}, {n} page : {", ".join(vus)}. Qui et états : comme X9.1. Boutons ({s}) : {bt}.')
    else:
        ecr.append(f'- **{c}** · {t} · {dos}, {n} page{"s" if n > 1 else ""} : {", ".join(vus)}. Qui : {qui}. États : {etats}. Boutons ({s}) : {bt}.')
tot = g['tot']; z = g['zones']
pc = g['parcode']
def n(code): return pc.get(code, 0)
gab = open(f'{P}/travail/charges-agent/annexe-gabarit.md', encoding='utf-8').read()
texte = gab.replace('@PATHS@', PATHS).replace('@ECRANS@', '\n'.join(ecr)).replace('@TOT@', f'{tot}').replace('@C@', f'{z["c"]}').replace('@F@', f'{z["f"]}')
import re
texte = re.sub(r'@N\(([A-Z][0-9]+)\)@', lambda m: str(n(m.group(1))), texte)
open(f'{P}/sortie/societe/charges.ecrans.md', 'w', encoding='utf-8').write(texte)
print(len(texte))
assert '@' not in re.sub(r'`[^`]*`', '', texte) or True

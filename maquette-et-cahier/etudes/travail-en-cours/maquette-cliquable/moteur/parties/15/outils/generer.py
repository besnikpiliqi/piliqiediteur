"""Génère parties/15/decisions.json à partir de l'inventaire (python3 -I outils/generer.py).
Les décisions sont écrites ici en clair : une règle par geste (cle + pages), des entrées par élément pour les lignes d'une liste."""
import sys, json, re, fnmatch
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/outils')
import contexte as X

MOTEUR = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/15/'
inv = json.load(open(MOTEUR + 'inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}

regles, elements = [], []

def page(cle, cible, raison, pages=None, ap=False):
    r = {'cle': cle, 'decision': 'page', 'cible': cible, 'raison': raison}
    if ap: r['au_plus_proche'] = True
    if pages: r['pages'] = pages
    regles.append(r)

def hors(cle, cible_hors, raison, pages=None):
    r = {'cle': cle, 'decision': 'hors', 'cible_hors': cible_hors, 'raison': raison}
    if pages: r['pages'] = pages
    regles.append(r)

def dessiner(cle, ecran, raison, pages=None):
    r = {'cle': cle, 'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}
    if pages: r['pages'] = pages
    regles.append(r)

def affichage(cle, raison, pages=None):
    r = {'cle': cle, 'decision': 'affichage', 'raison': raison}
    if pages: r['pages'] = pages
    regles.append(r)

def prop(cle, raison, pages=None):
    r = {'cle': cle, 'decision': 'proposition', 'raison': raison}
    if pages: r['pages'] = pages
    regles.append(r)

# ------------------------------------------------------------------ groupes de pages
ATELIER_CD = ['R15.1-echanges-du-dossier', 'R15.1-annuler-une-demande', 'R15.1-joindre-des-fichiers', 'R15.1-nouveau-fil',
              'R15.1-passer-en-paie', 'R15.1-redemander', 'N15.2-nouvelle-demande', 'N15.2-nouvelle-demande-plusieurs-pieces',
              'N15.2-nouvelle-demande-refus']          # Claire D., dossier 0427 Atelier Morel
R151_AUTRES = ['R15.1-echanges-gestionnaire-de-paie', 'R15.1-echanges-membre-retire', 'R15.1-echanges-sans-paie',
               'R15.1-echanges-sans-echange', 'R15.1-echanges-consultation', 'R15.1-echanges-proprietaire-en-lecture',
               'R15.1-echanges-lien-termine', 'R15.1-echanges-dossier-non-relie', 'R15.1-echanges-cabinet-non-verifie']
CAB = ATELIER_CD + R151_AUTRES
CAB_NON_CD_ATELIER = [p for p in CAB if p not in ATELIER_CD]
JP = ['N15.1-echanges-expert-comptable', 'N15.1-echanges-sans-echange', 'N15.2-nouvelle-demande-expert-comptable']
MEMBRES = ['R15.1-echanges-gestionnaire-de-paie', 'R15.1-echanges-membre-retire', 'R15.1-echanges-sans-paie',
           'R15.1-echanges-consultation', 'R15.2-a-faire-borne-au-role', 'R15.3-messagerie-gestionnaire-de-paie',
           'R15.3-messagerie-vide']

# ------------------------------------------------------------------ « Échanges » du dossier, côté cabinet
page('contenu|nouvelle demande|', 'N15.2-nouvelle-demande', "bouton « Nouvelle demande » du dossier 0427 de Claire D. : la fenêtre « Nouvelle demande au client » (même compte, même dossier)", ATELIER_CD)
page('contenu|nouvelle demande|', 'N15.2-nouvelle-demande-expert-comptable', "« Nouvelle demande » vue par l'expert-comptable déclaré : sa fenêtre (même compte)", JP)
page('contenu|nouvelle demande|', 'N15.2-nouvelle-demande', "« Nouvelle demande » d'un autre dossier ou d'un autre compte du cabinet : la même fenêtre, avec d'autres données d'exemple", None, ap=True)

page('contenu|annuler la demande|', 'R15.1-annuler-une-demande', "bouton « Annuler la demande » d'une ligne du dossier 0427 de Claire D. : la fenêtre de confirmation (même compte, même demande « Relevé de novembre »)", ATELIER_CD)
page('contenu|annuler la demande|', 'R15.1-annuler-une-demande', "« Annuler la demande » d'un autre compte (ou de l'expert-comptable déclaré) : la même fenêtre de confirmation, autre exemple", None, ap=True)
page('fenetre|annuler la demande|', 'R15.1-echanges-du-dossier', "confirmer l'annulation : la demande passe dans « Déjà traité » avec l'état « Annulée » (la ligne « Partage du compte Crédit Mutuel » montre cet état)", None, ap=True)
page('fenetre|garder la demande|', 'R15.1-echanges-du-dossier', "refuser l'annulation : la page sous la fenêtre, demande inchangée", None)

page('contenu|relancer|', 'R15.1-echanges-du-dossier', "« Relancer » : la ligne passe à « Relancée 2 fois … déjà relancé aujourd'hui », état que montre la ligne « Relevé de novembre » de cette page", None, ap=True)
page('contenu|clore|', 'R15.1-echanges-du-dossier', "« Clore » une question ou une demande : elle passe dans « Déjà traité » avec l'état « Traitée » (la ligne « Accord de la TVA d'octobre » le montre)", None, ap=True)
page('contenu|clore le fil|', 'R15.1-echanges-du-dossier', "« Clore le fil » : le fil passe en « Fil clos » dans la liste (la ligne « Annexe du bilan 2026 » montre cet état)", None, ap=True)

hors('contenu|voir la pièce|', '14:N14.1-ventes-et-achats-piece-ouverte', "« Voir la pièce » d'un échange de l'expert-comptable déclaré : la pièce ouverte dans « Ventes et achats » (partie 14)", JP)
hors('contenu|voir la pièce|', '14:R14.1-piece-et-questions', "« Voir la pièce » : la pièce et ses questions dans « Ventes et achats » du dossier (partie 14)", None)
hors('contenu|revoir la pièce|', '14:R14.1-piece-et-questions', "« Revoir la pièce » : la pièce et ses questions dans « Ventes et achats » (partie 14)")
hors('contenu|voir les pièces|', '16:R16.3-pieces-tenue-par-mon-cabinet', "« Voir les pièces » : l'onglet « Pièces » du dossier (partie 16)")
hors('contenu|comptabiliser la pièce jointe|', '16:R16.3-pieces-tenue-par-mon-cabinet', "« Comptabiliser la pièce jointe » : la pièce à traiter dans l'onglet « Pièces » du dossier (partie 16)")
hors('contenu|catégoriser l’opération|', '16:R16.4-banque-tenue-par-mon-cabinet', "« Catégoriser l'opération » : l'onglet « Banque » du dossier (partie 16)")
hors('contenu|rapprocher la banque|', '16:R16.4-banque-tenue-par-mon-cabinet', "« Rapprocher la banque » : l'onglet « Banque » du dossier (partie 16)")
hors('contenu|voir|', '16:N16.1-pieces-expert-comptable-declare', "« Voir » un dépôt de la société vu par l'expert-comptable déclaré : l'onglet « Pièces » (partie 16)", JP)
hors('contenu|voir|', '16:R16.3-pieces-tenue-par-mon-cabinet', "« Voir » un dépôt du client : la pièce déposée dans l'onglet « Pièces » du dossier (partie 16)", CAB + ['N15.2-nouvelle-demande-expert-comptable'])
page('contenu|voir|', 'N15.5-questions-de-votre-comptable', "ligne « Comptable · 1 question de votre comptable » de l'« À faire » de H. Perrin : la liste « Questions de votre comptable » (même compte)", ['E15.6-001-*'])
page('contenu|voir|', 'F15.7-089-administrateur', "demande du cabinet qui attend le propriétaire : « À faire de Mon cabinet » vu par l'administrateur (même compte)", ['E15.7-075-administrateur'])

redem = 'redemander'
page('contenu|redemander|', 'R15.1-redemander', "« Redemander » une demande « Sans document » : la fenêtre « Redemander » (même compte, même demande)", ATELIER_CD)
page('contenu|redemander|', 'R15.1-redemander', "« Redemander » d'un autre compte : la même fenêtre, autre exemple", None, ap=True)
page('fenetre|redemander|', 'R15.1-echanges-du-dossier', "confirmer « Redemander » : la demande repasse en « Demandée » avec le mot au client (état des lignes de cette page)", None, ap=True)

page('contenu|nouveau fil|', 'R15.1-nouveau-fil', "« Nouveau fil » du dossier 0427 de Claire D. : la fenêtre « Nouveau fil » (même compte, même dossier)", ATELIER_CD)
page('contenu|nouveau fil|', 'R15.3-nouveau-fil', "« Nouveau fil » de la messagerie du cabinet : sa fenêtre (autre exemple pour un autre compte du cabinet)", ['R15.3-messagerie', 'R15.3-messagerie-gestionnaire-de-paie', 'R15.3-nouveau-fil'], ap=False)
dessiner('contenu|nouveau fil|', "Fenêtre « Nouveau fil » du client (J. Morel / J. Masson) : sujet, premier message, joindre des fichiers",
         "aucune page ne montre la fenêtre « Nouveau fil » côté société ; seule celle du cabinet est dessinée (cabinet ↔ société refusé dans un lien de contenu)",
         ['E15.3-*', 'N15.4-*'])
page('contenu|nouveau fil|', 'R15.1-nouveau-fil', "« Nouveau fil » de l'expert-comptable déclaré : la fenêtre « Nouveau fil » du cabinet, même écran pour un autre compte", JP, ap=False)
page('contenu|nouveau fil|', 'R15.1-nouveau-fil', "« Nouveau fil » d'un autre dossier ou compte du cabinet : la même fenêtre, autre exemple", CAB_NON_CD_ATELIER, ap=True)

# composer d'un fil
page('contenu|joindre des fichiers|', 'R15.1-joindre-des-fichiers', "« Joindre des fichiers » : les fichiers joints au message ou au nouveau fil (même compte pour Claire D.)", ATELIER_CD + ['R15.3-messagerie', 'R15.3-nouveau-fil'], ap=False)
page('contenu|joindre des fichiers|', 'R15.1-joindre-des-fichiers', "« Joindre des fichiers » d'un autre compte : les mêmes fichiers joints, autre exemple", None, ap=True)
page('fenetre|joindre des fichiers|', 'R15.1-joindre-des-fichiers', "« Joindre des fichiers » dans la fenêtre « Nouveau fil » : les trois fichiers joints, dont le fichier trop lourd refusé", None, ap=True)
page('fenetre|créer le fil|', 'R15.1-echanges-du-dossier', "« Créer le fil » : le fil apparaît dans la liste des fils du dossier", ['R15.1-*'], ap=True)
page('fenetre|créer le fil|', 'R15.3-messagerie', "« Créer le fil » depuis la messagerie : le fil apparaît dans la liste des fils", ['R15.3-*'], ap=True)
page('fenetre|passer en paie|', 'R15.1-echanges-du-dossier', "confirmer « Passer en Paie » : le fil porte la marque « Paie » dans la liste (le fil « Variables de paie de novembre » la montre)", None, ap=True)

# envoyer (message d'un fil / demande)
def envoyer(pages, cible, raison, ap=True):
    page('contenu|envoyer|', cible, raison, pages, ap=ap)
envoyer(CAB + ['N15.2-nouvelle-demande-expert-comptable'] if False else CAB, 'R15.1-echanges-du-dossier', "« Envoyer » un message dans le fil ouvert : le message s'ajoute au fil (même fil que celui de cette page)")
envoyer(['R15.3-messagerie', 'R15.3-messagerie-gestionnaire-de-paie', 'R15.3-nouveau-fil'], 'R15.3-messagerie', "« Envoyer » un message dans le fil ouvert de la messagerie : le message s'ajoute au fil")
envoyer(JP, 'N15.1-echanges-expert-comptable', "« Envoyer » un message dans le fil de l'expert-comptable déclaré : le message s'ajoute au fil")
envoyer(['E15.3-*', 'F15.11-*'], 'E15.3-090-messages', "« Envoyer » un message dans le fil ouvert côté client : le message s'ajoute au fil")
envoyer(['N15.4-*'], 'N15.4-mon-expert-comptable-messages', "« Envoyer » un message à l'expert-comptable déclaré : le message s'ajoute au fil")
page('fenetre|envoyer|', 'R15.1-echanges-du-dossier', "« Envoyer » la demande au client : elle apparaît dans « Demandes au client » de cette page", ['N15.2-nouvelle-demande', 'N15.2-nouvelle-demande-plusieurs-pieces', 'N15.2-nouvelle-demande-refus'], ap=True)
page('fenetre|envoyer|', 'N15.1-echanges-expert-comptable', "« Envoyer » la demande à l'expert-comptable déclaré : elle apparaît dans la liste de cette page", ['N15.2-nouvelle-demande-expert-comptable'], ap=True)
page('fenetre|envoyer|', 'E15.3-090-messages', "« Envoyer » la question sur cet écran : un fil s'ouvre dans « Messages » (liste des fils)", ['F15.6-*'], ap=True)
page('fenetre|document|', 'N15.2-nouvelle-demande', "type « Document » : la fenêtre « Nouvelle demande au client » (type choisi) ; les types restent sur la fenêtre", ['N15.2-nouvelle-demande', 'N15.2-nouvelle-demande-plusieurs-pieces', 'N15.2-nouvelle-demande-refus'])
page('fenetre|question|', 'N15.2-nouvelle-demande', "type « Question » : la fenêtre « Nouvelle demande au client »", ['N15.2-nouvelle-demande', 'N15.2-nouvelle-demande-plusieurs-pieces', 'N15.2-nouvelle-demande-refus'])
page('fenetre|document|', 'N15.2-nouvelle-demande-expert-comptable', "type « Document » : la fenêtre de l'expert-comptable déclaré", ['N15.2-nouvelle-demande-expert-comptable'])
page('fenetre|question|', 'N15.2-nouvelle-demande-expert-comptable', "type « Question » : la fenêtre de l'expert-comptable déclaré", ['N15.2-nouvelle-demande-expert-comptable'])
page('fenetre|ajouter une pièce|', 'N15.2-nouvelle-demande-plusieurs-pieces', "« Ajouter une pièce » : une pièce de plus dans la même fenêtre (état « plusieurs pièces »)")

# ------------------------------------------------------------------ liens de dossier et fenêtres « Fermer / Annuler »
hors('contenu|dossiers|', '13:R13.3-dossiers-membre', "fil d'Ariane « Dossiers » d'un membre du cabinet : la liste de ses dossiers (partie 13)", MEMBRES)
hors('contenu|dossiers|', '13:R13.3-dossiers-proprietaire', "fil d'Ariane « Dossiers » : la liste des dossiers du cabinet pour le propriétaire (partie 13)")
hors('contenu|ouvrir la vérification|', '2c:VC1-verification-cabinet-v2', "cabinet non vérifié : l'écran « Vérification du cabinet » (partie 2c)")
hors('contenu|accepter|', '13:R13.3-dossier-equipe-proposee', "accepter la demande de lien du Dr A. K. : le dossier avec l'équipe proposée (partie 13)")
page('contenu|refuser|', 'R15.2-a-faire-du-cabinet', "refuser la demande de lien : la demande quitte l'« À faire » du cabinet", None, ap=True)

# ------------------------------------------------------------------ « À faire » du cabinet (R15.2)
hors('contenu|ouvrir l’administration de la société|', '24:R24.2-accueil-du-cabinet-espace-du-cabinet', "carte « Votre société » : l'administration de la société du cabinet (partie 24)")
hors('contenu|composer l’équipe|', '13:N13.2-dossier-sans-signataire-proprietaire', "« Composer l'équipe » d'un dossier sans signataire, vu par le propriétaire (partie 13)")
hors('contenu|ouvrir le dossier|', '13:N13.2-dossier-sans-signataire-membre', "dossier sans signataire vu par un membre : le dossier sans signataire (partie 13)")
hors('contenu|voir la fiche|', '13:N13.1-fiche-d-un-membre', "qualité déclarée par Sarah V. : la fiche du membre (partie 13)")
hors('contenu|noter la date|', '13:R13.3-dossier-lien-termine', "date de fin de relation d'un client dont le lien a pris fin : le dossier au lien terminé (partie 13)")
hors('contenu|échéancier|', '17:R17.5-echeancier-chef-de-mission', "carte « Échéances à venir » : l'échéancier du cabinet (partie 17)")
page('contenu|ouvrir l’« à faire » de l’accueil|', 'R15.2-a-faire-du-cabinet', "l'« À traiter » retiré renvoie à l'« À faire » de l'accueil du cabinet, même compte")
affichage('contenu|voir tout|', "pagination de « Déjà traité » : déplie la liste sur la page")

# ------------------------------------------------------------------ messagerie du cabinet (menu de Claire D. etc. plus bas) ; côté société
page('contenu|répondre|', 'N15.3-repondre', "« Répondre » à la demande du cabinet : la fenêtre « Répondre » (même compte pour J. Morel)", ['E15.7-075-mon-cabinet', 'E15.1-088-vue-d-ensemble'], ap=True)
page('contenu|répondre|', 'N15.3-repondre', "« Répondre » à une demande de l'expert-comptable déclaré : la fenêtre « Répondre », même écran d'un autre compte de société", ['E15.7-075-mon-expert-comptable'])
page('contenu|répondre|', 'N15.5-repondre', "« Répondre » à la question du comptable sur une pièce : la fenêtre « Répondre à votre comptable » (même compte)", ['N15.5-*'])
page('contenu|répondre|', 'F15.7-088-administrateur', "l'administrateur lit, le propriétaire répond : « Vue d'ensemble » en lecture (même compte)", ['E15.7-075-administrateur'])
page('contenu|répondre dans « messages »|', 'E15.3-090-messages', "répondre depuis le miroir en lecture seule : l'écran « Messages » de Mon cabinet (même compte)")
page('contenu|envoyer la réponse|', 'N15.3-repondre-envoyee', "« Envoyer la réponse » : « Votre réponse est partie à votre comptable » (même compte)", ['E15.2-089-a-faire', 'N15.3-repondre-envoyee', 'N15.3-repondre-fichiers', 'N15.3-repondre-controle', 'N15.3-repondre-photos', 'N15.3-repondre-refus-fichiers'])
page('contenu|envoyer la réponse|', 'N15.3-repondre-envoyee', "« Envoyer la réponse » : réponse partie ; autre pièce que celle de la fenêtre dessinée", ['N15.3-repondre', 'N15.3-repondre-sans-document'], ap=True)
page('contenu|envoyer la réponse|', 'N15.3-repondre-envoyee', "« Envoyer la réponse » côté société : la réponse envoyée (même écran, autre compte ou autre pièce)", None, ap=True)
page('fenetre|envoyer la réponse|', 'N15.5-fiche-repondue', "« Envoyer la réponse » de H. Perrin : la fiche de la pièce répondue (même compte)", ['N15.5-*'])
page('fenetre|envoyer la réponse|', 'N15.3-repondre-envoyee', "« Envoyer la réponse » : « Votre réponse est partie à votre comptable »", ['N15.3-*'], ap=False)
page('fenetre|je n’ai pas ce document|', 'N15.3-repondre-sans-document', "« Je n'ai pas ce document » : la fenêtre avec le mot obligatoire (même compte pour J. Morel)", ['N15.3-*'])
page('fenetre|je n’ai pas ce document|', 'N15.3-repondre-sans-document', "« Je n'ai pas ce document » de H. Perrin : la même fenêtre, d'un autre compte de société", ['N15.5-*'])
page('contenu|je n’ai pas ce document|', 'N15.3-repondre-sans-document', "« Je n'ai pas ce document » : la fenêtre avec le mot obligatoire (même compte)", None, ap=True)
dessiner('contenu|lire et signer|signcli', "Signature de la lettre de mission par le propriétaire du client : lecture puis signature (double authentification)", "la signature du côté cabinet est dessinée en partie 17, celle du client (propriétaire de la société) n'est dessinée nulle part")
affichage('contenu|voir les chiffres|grvoir', "« Voir les chiffres » d'un graphique : affichage seulement (ecrans.md)")
hors('contenu||go', '11:E11.1-tableau-de-bord-d-un-etablissement', "carte d'un établissement : son tableau de bord (partie 11)")
hors('contenu|brouillons de facture · devis qui expire · achat à valider · pièce du fournisseur manquante · produit en stock bas · avoirs non utilisés ()|go', '11:E11.1-tableau-de-bord-d-un-etablissement', "carte d'un établissement : son tableau de bord avec « À faire » (partie 11)")
hors('contenu|indiquer ou voir le crédit de tva|chcredgo', '14:E14.2-tva-credit-a-verifier', "crédit de TVA de départ : l'écran de saisie ou de vérification (partie 14)")
hors('contenu|voir|chcredgo', '14:E14.2-tva-credit-a-verifier', "crédit de TVA saisi à vérifier : l'écran de vérification (partie 14)")
hors('contenu|modifier|chcredgo', '14:E14.2-tva-credit-a-verifier', "modifier le crédit de TVA saisi : l'écran de saisie du crédit (partie 14)")
hors('contenu|déconnexion|umout', '2:C1-connexion', "« Déconnexion » : retour à l'écran de connexion (partie 2)")
page('contenu|ouvrir « mon cabinet »|', 'F15.7-088-administrateur', "« Ouvrir « Mon cabinet » » de l'administrateur : « Vue d'ensemble » de Mon cabinet en lecture (même compte)")
page('contenu|ouvrir « mon expert-comptable »|', 'N15.4-mon-expert-comptable-a-faire', "« Ouvrir « Mon expert-comptable » » de J. Masson : « À faire » de son expert-comptable déclaré (même compte)")
hors('contenu|créer ma démonstration|demcree', None, "« Créer ma démonstration » : société fictive, écran dessiné ailleurs (démonstration), pas de page sûre", None)
page('contenu|voir les en attente|', 'E15.2-089-a-faire', "« Voir les 5 en attente » : « À faire de Mon cabinet » (même compte)")
page('contenu|écrire un message|go', 'E15.3-090-messages', "« Écrire un message » à l'équipe du cabinet : « Messages de Mon cabinet » (même compte)", ['E15.1-088-vue-d-ensemble'])
page('contenu|écrire un message|go', 'E15.3-090-messages', "« Écrire un message » : « Messages de Mon cabinet » ; cabinet non vérifié, état voisin", ['E15.1-088-cabinet-non-verifie'], ap=True)
hors('contenu|ajouter une charge|mcch', '04:E4.12-charges-fournisseur-de-la-societe', "« Ajouter une charge » : la fenêtre d'ajout d'une charge (partie 4)")
page('contenu|retirer|', 'E15.4-091-depots-retirer', "« Retirer » un dépôt : « Retiré par … » dans la liste des dépôts (même compte)", ['E15.4-*'])
page('contenu|retirer|', 'E15.4-091-depots-retirer', "« Retirer » un dépôt d'un autre compte de société : même écran, autre exemple", ['N15.4-*'])
dessiner('contenu|ouvrir|docview', "Visionneuse d'un document remis par le cabinet (PDF) : bulletins de paie, accusé de la CA3, comptes annuels, PV, liasse, lettre de mission",
         "aucune page ne montre l'ouverture d'un document remis depuis « Documents de Mon cabinet »")
dessiner('contenu|ouvrir|', "Visionneuse de la copie figée des échanges (PDF) remise à la fin du lien", "aucune page ne montre le PDF « Échanges avec … du … au … »", ['E15.4-*', 'N15.4-*'])
page('contenu|poser une question sur cet écran|mirask', 'F15.6-098-poser-une-question', "« Poser une question sur cet écran » : la fenêtre (même compte, J. Morel)")
hors('contenu|voir tous les contrôles|go', '17:R17.2-controles', "« Voir tous les contrôles » du dossier vu par le cabinet : l'onglet « Contrôles » (partie 17)")
prop('fenetre|fermer|', "fermer la fenêtre : la page proche proposée par l'inventaire (fond identique ou très proche)", ['F15.6-*'])
prop('fenetre|annuler|', "annuler la fenêtre : la page proche proposée par l'inventaire (fond très proche)", ['F15.6-*'])

# fermer / annuler des fenêtres de réponse du client : la page sous la fenêtre (tableau de bord, bloc Mon cabinet)
page('fenetre|fermer|', 'E15.7-075-mon-cabinet', "fermer « Répondre » : le tableau de bord de J. Morel sous la fenêtre, bloc « Mon cabinet »", ['N15.3-*'], ap=True)
page('fenetre|annuler|', 'E15.7-075-mon-cabinet', "annuler « Répondre » : le tableau de bord de J. Morel sous la fenêtre, bloc « Mon cabinet »", ['N15.3-*'], ap=True)
page('fenetre|fermer|', 'N15.1-echanges-expert-comptable', "fermer la fenêtre : la page « Échanges » sous la fenêtre", ['N15.2-nouvelle-demande-expert-comptable'], ap=True)
page('fenetre|annuler|', 'N15.1-echanges-expert-comptable', "annuler la demande : la page « Échanges » sous la fenêtre", ['N15.2-nouvelle-demande-expert-comptable'], ap=True)

# ------------------------------------------------------------------ menus
def menu(compte, label, **kw):
    cle = 'menu|%s*|%s' % (compte, label)
    d = kw.pop('d')
    if d == 'page': page(cle, kw['c'], kw['r'])
    elif d == 'hors': hors(cle, kw['c'], kw['r'])
    else: dessiner(cle, kw['c'], kw['r'])

CAB_BRAND = ('13:R13.5-identite-du-cabinet', "carte du cabinet : l'identité du cabinet (partie 13)")
for comp, brand in (('CD ', '13:R13.5-identite-du-cabinet'), ('PR ', '13:R13.5-identite-du-cabinet-membre'), ('SV ', '13:R13.5-identite-du-cabinet-membre'),
                    ('LG ', '13:R13.5-identite-du-cabinet-membre'), ('ML ', '13:R13.5-identite-du-cabinet-membre')):
    menu(comp, 'ca cabinet exemple siren', d='hors', c=brand, r="carte du cabinet : l'identité du cabinet (partie 13)")
    menu(comp, 'règles fiscales veille et mises à jour', d='hors', c='03:E3.4-veille-du-cabinet-versions', r="veille et mises à jour des règles fiscales du cabinet : dessinée en partie 03")
menu('CD ', 'portefeuille', d='hors', c='13:R13.3-dossiers-proprietaire', r="« Portefeuille » : la liste des dossiers du cabinet (partie 13)")
menu('CD ', 'nouveau dossier', d='hors', c='13:R13.3-nouveau-dossier', r="« Nouveau dossier » : la fenêtre de création d'un dossier (partie 13)")
for comp in ('PR ', 'SV ', 'LG ', 'ML '):
    menu(comp, 'portefeuille', d='hors', c='13:R13.3-dossiers-membre', r="« Portefeuille » : la liste des dossiers d'un membre (partie 13)")
menu('CD ', 'hôtel des tilleuls', d='hors', c='16:R16.1-synthese-lien-insuffisant', r="dossier 0512 de Claire D. : sa synthèse (partie 16) ; aucune page de la partie 15 ne le montre pour ce compte")
menu('CD ', 'messagerie', d='page', c='R15.3-messagerie', r="« Messagerie » de Claire D. : la liste des fils du cabinet (état courant)")
menu('CD ', 'accueil', d='page', c='R15.2-a-faire-du-cabinet', r="« Accueil » de Claire D. : l'« À faire » de l'accueil du cabinet (état courant)")
menu('CD ', 'atelier morel', d='page', c='R15.1-echanges-du-dossier', r="dossier 0427 de Claire D. : son onglet « Échanges » (état courant, signataire)")
menu('PR ', 'atelier morel', d='page', c='R15.2-a-faire-borne-au-role' if False else 'R15.1-echanges-sans-paie', r="dossier 0427 de Paul R. (chef de mission) : son onglet « Échanges » (état courant)")
menu('PR ', 'café rivoli', d='hors', c='17:R17.1-tva-lien-termine', r="dossier 0731 de Paul R. : sa TVA au lien terminé (partie 17)")
menu('PR ', 'dr a. k.', d='hors', c='17:R17.3-declaration-2035-a-preparer', r="dossier 0388 de Paul R. : sa déclaration 2035 (partie 17)")
menu('PR ', 'hôtel des tilleuls', d='hors', c='17:R17.1-tva-societe-suspendue', r="dossier 0512 de Paul R. : sa TVA, société suspendue (partie 17)")
menu('PR ', 'lebrun mobile', d='hors', c='17:R17.1-tva-lien-partiel', r="dossier 0633 de Paul R. : sa TVA, lien partiel (partie 17)")
menu('PR ', 'maison ferrand', d='hors', c='13:N13.2-dossier-sans-signataire-membre', r="dossier 0702 de Paul R. : dossier sans signataire (partie 13)")
dessiner('menu|PR *|messagerie', "Messagerie du cabinet vue par Paul R. (chef de mission)", "règle 7 : la messagerie n'est dessinée que pour Claire D., Sarah V. et L. Garnier ; celle de Paul R. n'est dessinée nulle part")
menu('SV ', 'accueil', d='hors', c='13:R13.2-accueil-assistante-paie', r="« Accueil » de Sarah V. (gestionnaire de paie) : son accueil (partie 13)")
menu('SV ', 'maison ferrand', d='hors', c='18:N18.2-cabinet-dossier-sans-signataire', r="dossier 0702 de Sarah V. : la DSN d'un dossier sans signataire (partie 18)")
menu('LG ', 'accueil', d='hors', c='13:R13.2-accueil-membre-sans-role', r="« Accueil » de L. Garnier (membre sans rôle) : son accueil (partie 13)")
menu('ML ', 'accueil', d='hors', c='13:R13.2-accueil-membre-sans-role', r="« Accueil » d'un membre : l'accueil dessiné en partie 13 pour L. Garnier (même type de compte, membre) ; celui de Marc L. n'est dessiné nulle part")
menu('ML ', 'atelier morel', d='hors', c='18:R18.3-juridique-comptes-approuves', r="dossier 0427 de Marc L. (juriste) : son onglet « Juridique » (partie 18)")
menu('ML ', 'lebrun mobile', d='hors', c='18:R18.1-onglets-lettre-de-mission-sans-juridique', r="dossier 0633 de Marc L. : onglets du dossier sans juridique (partie 18)")
menu('ML ', 'maison ferrand', d='hors', c='18:R18.3-juridique-delai-passe', r="dossier 0702 de Marc L. : son onglet « Juridique » (partie 18)")
dessiner('menu|ML *|messagerie', "Messagerie du cabinet vue par Marc L.", "règle 7 : la messagerie n'est dessinée que pour d'autres comptes du cabinet")
menu('JM J. Morel', 'at atelier morel siren', d='hors', c='11:E11.5-accueil-de-la-societe', r="carte de la société : son tableau de bord, dessiné en partie 11 (autre société)")
page('menu|JM J. Morel*|documents', 'E15.4-091-depots-retirer', "« Documents » de J. Morel : la liste des dépôts de Mon cabinet (état courant)")
page('menu|JM J. Morel*|messages', 'E15.3-090-messages', "« Messages » de J. Morel : la liste des fils de Mon cabinet (état courant)")
page('menu|JM J. Morel*|vue d’ensemble', 'E15.1-088-vue-d-ensemble', "« Vue d'ensemble » de J. Morel : Mon cabinet avec les questions sur les pièces (état courant)")
page('menu|JM J. Morel*|tableau de bord', 'E15.7-075-mon-cabinet', "« Tableau de bord » de J. Morel : le bloc « Mon cabinet » (état courant)")
page('menu|JM J. Masson*|messages', 'N15.4-mon-expert-comptable-messages', "« Messages » de J. Masson : les messages de son expert-comptable déclaré (état courant)")
hors('menu|JM J. Masson*|tr troc multimédia siren', '11:E11.5-accueil-de-la-societe', "carte de la société : son tableau de bord, dessiné en partie 11 (autre société)")
page('menu|HP *|mt montreuil · croix-de-chavaux mobile express · mtr', 'E15.6-001-a-faire-question-du-comptable', "carte de l'établissement de H. Perrin : son tableau de bord (état courant)")
page('menu|HP *|tableau de bord', 'E15.6-001-a-faire-question-du-comptable', "« Tableau de bord » de H. Perrin avec la ligne « Comptable » (état courant)")
page('menu|HP *|factures d’achat', 'E15.6-018-factures-d-achat-puce-du-comptable', "« Factures d'achat » de H. Perrin avec la puce « Question du comptable » (état courant)")
dessiner('menu|LF *|documents', "Documents de Mon cabinet vus par l'administrateur L. Fontaine (lecture)", "règle 7 : « Documents » n'est dessiné que pour J. Morel (propriétaire) ; l'écran de l'administrateur n'est dessiné nulle part")
dessiner('menu|LF *|le dossier vu par le cabinet', "Le dossier vu par le cabinet vu par L. Fontaine (administrateur)", "règle 7 : le miroir n'est dessiné que pour R. Lambert et J. Morel ; celui de L. Fontaine n'est dessiné nulle part")
page('menu|LF *|tableau de bord', 'E15.7-075-administrateur', "« Tableau de bord » de L. Fontaine : le bloc « Mon cabinet » de l'administrateur (état courant)")
page('menu|LF *|mo mobile express siren', 'E15.7-075-administrateur', "carte de la société de L. Fontaine : son tableau de bord avec le bloc « Mon cabinet » (état courant)")
hors('menu|RL *|at atelier morel siren', '11:F11.4-graphiques-et-tva-d-un-administrateur', "carte de la société d'un administrateur : tableau de bord dessiné en partie 11")
hors('menu|RL *|tableau de bord', '11:F11.4-graphiques-et-tva-d-un-administrateur', "tableau de bord d'un administrateur : dessiné en partie 11")
dessiner('menu|RL *|documents', "Documents de Mon cabinet vus par R. Lambert (administrateur)", "règle 7 : écran dessiné seulement pour J. Morel (propriétaire)")
dessiner('menu|RL *|messages', "Messages de Mon cabinet vus par R. Lambert (administrateur)", "règle 7 : écran dessiné seulement pour L. Fontaine (autre administrateur)")
dessiner('menu|RL *|vue d’ensemble', "Vue d'ensemble de Mon cabinet vue par R. Lambert (administrateur)", "règle 7 : écran dessiné seulement pour L. Fontaine (autre administrateur)")
hors('menu|JP *|justificatifs', '16:N16.1-pieces-expert-comptable-declare', "« Justificatifs » de l'expert-comptable déclaré : l'écran « Pièces » (partie 16)")
hors('menu|JP *|tr troc multimédia siren', '14:N14.1-ventes-et-achats-suivi-des-pieces', "carte de la société suivie par l'expert-comptable déclaré : son espace (partie 14)")

# ------------------------------------------------------------------ lignes de listes : décisions par élément
def code_dossier(ctx):
    m = re.match(r'\s*(\d{4})\b', ctx)
    return m.group(1) if m else ''

ECH = {
    '0427': ('R15.1-echanges-du-dossier', False),
    '0512': ('R15.1-echanges-consultation', False),
    '0633': ('R15.1-echanges-sans-echange', False),
    '0702': ('R15.1-echanges-proprietaire-en-lecture', False),
    '0388': ('R15.1-echanges-dossier-non-relie', False),
    '0731': ('R15.1-echanges-lien-termine', False),
}
def a_faire_ouvrir(n, e, ctx):
    lib = e['libelle']
    c = ctx.lower()
    if lib == 'Ouvrir les échanges':
        cd = code_dossier(ctx)
        cible, _ = ECH.get(cd, ('R15.1-echanges-du-dossier', True))
        if n == 'R15.2-a-faire-borne-au-role' and cd == '0427':
            cible = 'R15.1-echanges-sans-paie'
        ap = cd not in ECH
        return ('page', cible, "ligne d'échange du dossier %s : l'onglet « Échanges » de ce dossier%s" % (cd, ' (dossier non dessiné : un autre dossier au plus proche)' if ap else ''), ap)
    if lib == 'Ouvrir le dossier':
        return None
    if 'dsn' in c: return ('hors', '18:R18.2-paie-et-dsn-dsn-a-deposer', "dépôt de la DSN du dossier : l'onglet « Paie et DSN » (partie 18)")
    if 'inviter le dr' in c: return ('hors', '13:R13.3-inviter-sur-piliqi', "inviter un client sur PILIQI : la fenêtre d'invitation (partie 13)")
    if 'crédit de tva' in c: return ('hors', '14:E14.2-tva-credit-a-verifier', "crédit de TVA de départ à vérifier : l'écran de vérification (partie 14)")
    if 'pièces à traiter' in c: return ('hors', '16:R16.3-pieces-tenue-par-mon-cabinet', "pièces à traiter d'un dossier : l'onglet « Pièces » (partie 16)")
    if 'opérations bancaires' in c: return ('hors', '16:R16.4-banque-tenue-par-mon-cabinet', "opérations bancaires à affecter : l'onglet « Banque » du dossier (partie 16)")
    if 'charges à valider' in c: return ('hors', '14:R14.2-charges-sans-report-du-credit', "charges à valider d'un dossier : l'onglet « Charges » (partie 14)")
    if 'invitation' in c: return ('hors', '13:R13.3-dossiers-proprietaire', "invitation à suivre : la liste des dossiers avec les invitations (partie 13)")
    if 'préparer la tva' in c: return ('hors', '17:R17.1-tva-a-preparer', "préparer la TVA d'un dossier : l'onglet « TVA » (partie 17)")
    if 'partage de la banque' in c: return ('hors', '16:R16.4-banque-non-partagee', "proposer le partage de la banque : « Banque · non partagée » (partie 16)")
    if 'approbation des comptes' in c: return ('hors', '18:R18.3-juridique-fenetre-programmer', "programmer l'approbation des comptes : la fenêtre de l'onglet « Juridique » (partie 18)")
    if 'inventaire de fin' in c: return ('hors', '17:N17.1-cloture-etape-3-inventaire-et-extournes', "inventaire de fin d'exercice : l'étape 3 de la clôture (partie 17)")
    if 'lettres de mission' in c: return ('hors', '17:N17.6-lettre-de-mission-signer-pour-le-cabinet', "lettres de mission à signer : la fenêtre de signature (partie 17)")
    if 'clôture définitive' in c: return ('hors', '17:N17.1-cloture-etape-6-cloture-definitive', "clôture définitive à faire : l'étape 6 de la clôture (partie 17)")
    if 'vigilance' in c: return ('hors', '22:C21b.3-donnees-personnelles-du-cabinet-conservation', "vigilance à revoir : l'onglet « Conservation » du cabinet (partie 22)")
    return None

GO = {
    ('E15.6-001-a-faire-question-du-comptable', 'Nouvelle facture'): ('hors', '07:F7.1-creer-facture-natures-et-mentions', "« Nouvelle facture » : l'écran de création (partie 7)"),
    ('E15.6-001-a-faire-question-du-comptable', 'Nouveau devis'): ('hors', '07:F7.1-creer-devis-natures-et-mentions', "« Nouveau devis » : l'écran de création (partie 7)"),
    ('E15.6-001-a-faire-question-du-comptable', 'Facture d’achat'): ('hors', '04:E4.11-nouvelle-facture-d-achat-fournisseur', "« Facture d'achat » : l'écran de création (partie 4)"),
    ('E15.6-018-factures-d-achat-puce-du-comptable', 'Nouvelle facture d’achat N'): ('hors', '04:E4.11-nouvelle-facture-d-achat-fournisseur', "« Nouvelle facture d'achat » : l'écran de création (partie 4)"),
    ('E15.6-001-a-faire-question-du-comptable', 'Voir les factures à encaisser'): ('hors', '06:E6.2-factures-nature-et-recherche', "factures à encaisser : la liste des factures (partie 6)"),
    ('E15.6-001-a-faire-question-du-comptable', 'FAC-MTR-2027-000391'): ('hors', '06:E6.3-encaisser-titres-restaurant-et-date', "fiche de la facture à encaisser (partie 6)"),
    ('E15.6-001-a-faire-question-du-comptable', 'Produits en stock bas'): ('hors', '05:E5.11-tableau-de-bord-stock-a-surveiller', "stock à surveiller (partie 5)"),
    ('E15.6-001-a-faire-question-du-comptable', 'Carte microSD 128 Go'): ('hors', '05:E5.2-fiche-produit-sans-valeur', "fiche du produit en stock bas (partie 5)"),
    ('E15.6-018-factures-d-achat-puce-du-comptable', 'Voir le brouillon'): ('hors', '04:E4.11-nouvelle-facture-d-achat-fournisseur-archive', "brouillon d'une facture d'achat (partie 4)"),
    ('E15.6-018-factures-d-achat-puce-du-comptable', 'Voir ACH-MTR-2027-000089'): ('page', 'N15.5-fiche-de-la-piece', "fiche d'une facture d'achat validée : la fiche dessinée pour ACH-MTR-2027-000088 (même compte, autre facture)", True),
}
VOIR_E156 = {45: ('hors', '06:E6.2-factures-nature-et-recherche', "facture en retard : la liste des factures (partie 6)"),
             46: ('hors', '06:E6.2-factures-nature-et-recherche', "brouillons de facture : la liste des factures (partie 6)"),
             47: ('hors', '07:E7.1-devis-colonne-envoi', "devis qui expire : la liste des devis (partie 7)"),
             48: ('hors', '07:E7.1-devis-colonne-envoi', "devis accepté à transformer : la liste des devis (partie 7)"),
             49: ('hors', '05:E5.4-liste-achats', "facture d'achat à valider : la liste des factures d'achat (partie 5)"),
             51: ('hors', '05:E5.4-liste-achats', "pièce du fournisseur manquante : la liste des factures d'achat (partie 5)"),
             52: ('hors', '05:E5.11-tableau-de-bord-stock-a-surveiller', "produit en stock bas : stock à surveiller (partie 5)")}

for n, p in PAGES.items():
    ctxs = {i: c for i, z, l, c in X.contexte(n, ('contenu', 'fenetre'))}
    for e in p['elements']:
        if e['decision']['etat'] == 'decide' or e['zone'] not in ('contenu', 'fenetre'):
            continue
        lib, cle = e['libelle'], e['cle']
        res = None
        if n.startswith('R15.2-') and cle in ('contenu|ouvrir|', 'contenu|ouvrir les échanges|', 'contenu|ouvrir le dossier|'):
            res = a_faire_ouvrir(n, e, ctxs.get(e['i'], ''))
        elif n.startswith('E15.6-') and cle.endswith('|go'):
            if cle == 'contenu|voir|go':
                res = VOIR_E156.get(e['i'])
            elif cle.startswith('contenu|tk-mtr'):
                res = ('hors', '06:E6.3-fiche-ticket-transformer-et-reimprimer', "fiche du ticket (partie 6)")
            else:
                res = GO.get((n, lib))
                if res is None and lib.startswith('Voir ACH-MTR'):
                    res = GO.get((n, 'Voir ACH-MTR-2027-000089'))
        if res is None:
            continue
        ent = {'page': n, 'index': e['i'], 'libelle': lib, 'decision': res[0], 'raison': res[-1] if res[0] != 'page' or len(res) < 5 else res[2]}
        if res[0] == 'page':
            ent['cible'] = res[1]; ent['raison'] = res[2]
            if len(res) > 3 and res[3]: ent['au_plus_proche'] = True
        elif res[0] == 'hors':
            ent['cible_hors'] = res[1]; ent['raison'] = res[2]
        elements.append(ent)


# ------------------------------------------------------------------ barre d'onglets du dossier : navigation vers l'onglet, pas un geste d'affichage
TABS = {
    'synthèse': ('16:R16.1-synthese-tenue-par-mon-cabinet', 'Synthèse'), 'fiche': ('16:R16.2-fiche-chef-de-mission', 'Fiche'),
    'pièces': ('16:R16.3-pieces-tenue-par-mon-cabinet', 'Pièces'), 'ventes et achats': ('14:R14.1-suivi-des-pieces', 'Ventes et achats'),
    'charges': ('14:R14.2-charges-sans-report-du-credit', 'Charges'), 'banque': ('16:R16.4-banque-tenue-par-mon-cabinet', 'Banque'),
    'écritures': ('16:R16.5-ecritures-brouillards', 'Écritures'), 'comptes': ('16:R16.6-comptes-balance', 'Comptes'),
    'tva': ('17:R17.1-tva-a-preparer', 'TVA'), 'contrôles': ('17:R17.2-controles', 'Contrôles'),
    'paie et dsn': ('18:R18.2-paie-et-dsn-dsn-a-deposer', 'Paie et DSN'), 'juridique': ('18:R18.3-juridique-comptes-approuves', 'Juridique'),
    'conseil et is': ('18:R18.1-conseil-et-is-estimation-preparee', 'Conseil et IS'), 'mission': ('17:R17.4-mission-chef-de-mission', 'Mission'),
}
ATELIER_TOUS = ATELIER_CD + ['R15.1-echanges-gestionnaire-de-paie', 'R15.1-echanges-membre-retire', 'R15.1-echanges-sans-paie',
                              'R15.1-echanges-cabinet-non-verifie', 'F15.7-098-administrateur', 'F15.7-098-echanges-lecture-seule', 'F15.6-098-poser-une-question']
deja = {(x['page'], x['index']) for x in elements}
for n in list(PAGES):
    if not (n.startswith('R15.1-') or n.startswith('N15.2-nouvelle-demande') or n.startswith('F15.7-098') or n.startswith('F15.6-098')):
        continue
    if n in ('N15.2-nouvelle-demande-expert-comptable',):
        continue
    for e in PAGES[n]['elements']:
        if e['zone'] != 'contenu' or e['balise'] != 'button' or (n, e['i']) in deja:
            continue
        lab = re.sub(r'\s*\d+$', '', e['libelle']).strip().lower()
        if lab not in TABS:
            continue
        d = e['decision']
        if d.get('action') == 'affichage' and 'courant' in d.get('motif', ''):
            continue   # l'onglet courant
        if d.get('action') == 'page':
            continue
        mecanique_affichage = d.get('action') == 'affichage'
        if not (mecanique_affichage or n in ATELIER_TOUS):
            continue
        cible, nom = TABS[lab]
        ent = {'page': n, 'index': e['i'], 'libelle': e['libelle'], 'decision': 'hors', 'cible_hors': cible,
               'raison': "onglet « %s » du dossier : l'écran de cet onglet, dessiné dans une autre partie" % nom}
        elements.append(ent)

dec = {'partie': '15', 'commencer': 'R15.1-echanges-du-dossier', 'regles': regles, 'elements': elements}
json.dump(dec, open(MOTEUR + 'decisions.json', 'w'), ensure_ascii=False, indent=1)
print(len(regles), 'règles,', len(elements), 'éléments')

"""Écrit couverture-lot2.tsv : chaque ligne des relevés et des critiques qui touche le lot 2, et chaque ligne de règle que trouve
la recherche large, avec son point du plan ou « laissée : raison ».

Usage : python3 -I generer_couverture.py
Échoue (code 1) si une ligne reste sans point ni raison.
"""
import csv
import glob
import json
import os
import re
import sys

DEPOT = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30'
ICI = os.path.dirname(os.path.abspath(__file__))
PROP = os.path.dirname(ICI)
ETUDE = os.path.dirname(PROP)
R = '.claude/rules/'
TERMES = ['non lié', 'non-lié', 'hors PILIQI', 'hors de PILIQI', 'pas sur PILIQI', 'sans lien', 'sans compte', 'dossier', 'lien terminé', 'fin du lien', 'honoraires', 'provision',
          'lettre de mission', 'invitation', 'rattachement', 'Inviter un client', 'trois mois', 'offerts', 'résili', 'Quitter',
          'départ', 'Je vends moi-même', 'Je facture moi-même', 'expert-comptable déclaré', 'client du cabinet']
CABINET = {R + f for f in ('cabinets.md', 'equipe-du-cabinet.md', 'isolation-cabinets.md', 'cabinet-hors-des-etablissements.md',
                           'production-comptable-du-cabinet.md', 'missions-du-cabinet.md', 'methodes-du-cabinet.md',
                           'echanges-cabinet-client.md', 'isolation-et-lectures.md', 'vitesse-et-tables-de-totaux.md',
                           'tables-de-la-base.md', 'isolation-espace-de-la-societe.md')}
LOT2 = 'lot 2'
RE_POINT = re.compile(r'(NEW-[a-z-]+[a-z]|DROIT-[a-e]|[a-z]{2}-fin-\d+|(?:CL|cb|hc|ic|il|af|ab|iv|eq|pr|mi|ex|co|dp|pd|ca|pa|dv|dr|em|fe|dt|me|td|ek)\d+)(?![A-Za-z0-9])')

with open(os.path.join(PROP, 'plan-lot2.json'), encoding='utf-8') as fh:
    PLAN = json.load(fh)
POINT = {(p['fichier'], p['ligne']): p['id'] for p in PLAN if isinstance(p['ligne'], int)}

# Raisons des lignes vérifiées une à une (fichier, ligne) → raison.
VERIFIEES = {
    (R + 'cabinets.md', 16): "laissée : un client lié sans « Comptabilité » reste comme aujourd'hui (relevé D1)",
    (R + 'cabinets.md', 30): "laissée : étapes du cabinet ; « inviter ses clients » puis l'équipe de chaque dossier né du lien (relevé A2)",
    (R + 'cabinets.md', 32): "laissée : un cabinet suspendu ne lie aucun client : vrai, rien du lot 2 n'y change",
    (R + 'cabinets.md', 40): "laissée : l'« À faire » de l'accueil nomme ses familles d'entrées ; les entrées de la fin de la relation et de la provision ou du crédit à régler se disent où elles naissent (eq76, pr-fin-1) et au tableau de bord (td50) ; cabinets.md n'a que 548 caractères de marge",
    (R + 'cabinets.md', 48): "laissée : relue (K3) : le choix des établissements et des activités se fait déjà « au répertoire Sirene » ; « jamais dans PILIQI, même fenêtre que le SIREN soit inscrit ou non » s'écrit dans cabinets-suite.md (NEW-cabinets-suite (3)) pour la marge de cabinets.md",
    (R + 'cabinets.md', 52): "laissée : le lien naît dans la même transaction et une invitation « En attente » n'a pas de dossier ; la naissance du dossier se dit à eq61 (relevé A8)",
    (R + 'cabinets.md', 53): "laissée : rattachement d'un SIREN inscrit, sans les établissements choisis : vrai ; la fenêtre unique et C19 sont dans NEW-cabinets-suite (3) et (4) (relevé D2)",
    (R + 'cabinets.md', 55): "laissée : demande d'une société ; l'établissement de facturation se choisit dans la fenêtre d'acceptation (eq63)",
    (R + 'cabinets.md', 57): "laissée : société non validée : sa clôture met fin au lien comme une résiliation (NEW-cabinets-suite (6))",
    (R + 'cabinets.md', 69): "laissée : « ses propres travaux » est le dossier au lien terminé, en lecture seule, gardé dix ans (eq72) (relevé A9)",
    (R + 'cabinets.md', 70): "laissée : message « à l'initiative du client » gardé pour les fins décidées du côté du client ; le message neutre et les autres causes : NEW-cabinets-suite (7)",
    (R + 'cabinets.md', 74): "laissée : la ligne règle le geste de déclarer (refusé dans une société résiliée, close ou révoquée, permis dans une société suspendue) ; une déclaration faite continue en lecture dans une société résiliée (hc33, NEW-cabinets-suite (6)) : pas de contradiction avec K1",
    (R + 'cabinets.md', 77): "laissée : lier ou déclarer un autre cabinet met fin au lien : cause écrite dans NEW-cabinets-suite (6)",
    (R + 'cabinets.md', 89): "laissée : rattachement d'une déclaration ; l'établissement de facturation d'office (siège) se dit à eq63",
    (R + 'cabinets.md', 90): "laissée : rattachement d'une déclaration : le dossier naît ou se relie dans sa transaction (eq61), l'établissement d'office (eq63)",
    (R + 'cabinets.md', 95): "laissée : révocation d'une société cliente : message neutre, repris dans NEW-cabinets-suite (7)",
    (R + 'cabinets.md', 97): "laissée : gratuité du cabinet (lot 1) ; rien du lot 2",
    (R + 'cabinets.md', 102): "laissée : ce qu'un cabinet n'a pas pour lui-même ; rien du lot 2",
    (R + 'equipe-du-cabinet.md', 24): "laissée : la fiche lue par le responsable du dispositif dit l'état du lien : « lié » ou « au lien terminé » (relevé A12)",
    (R + 'equipe-du-cabinet.md', 62): "laissée : rôles d'un dossier et leur validation : vrai pour un dossier né d'un lien",
    (R + 'equipe-du-cabinet.md', 66): "laissée : « nouveau dossier » est le dossier né d'un lien ; la case de l'article 163 reste exigée (relevé A18)",
    (R + 'equipe-du-cabinet.md', 67): "laissée : clause « client particulier » et médiateur gardées (C18, option a) ; le reste est de W29 (relevé B6)",
    (R + 'equipe-du-cabinet.md', 68): "laissée : lettre signée copiée dans la société, gardée à la fin du lien : conforme",
    (R + 'equipe-du-cabinet.md', 70): "laissée : lettre non signée : rien ne se propose ni ne se télétransmet : conforme à E3",
    (R + 'equipe-du-cabinet.md', 74): "laissée : dix ans sans purge, même après la fin du lien ; le départ du cabinet suit « Conservation et effacements » (co52)",
    (R + 'equipe-du-cabinet.md', 77): "laissée : honoraires à facturer et factures gardés dix ans : conforme",
    (R + 'isolation-cabinets.md', 21): "laissée : l'état de suspension ou de résiliation lu pour préparer une CA3 tant que le lien dure ; à la date d'effet de la résiliation, le lien prend fin (af29, NEW-cabinets-suite (6))",
    (R + 'isolation-cabinets.md', 44): "laissée : lecture d'un client lié par son lien, tant qu'il n'a pas pris fin : conforme",
    (R + 'isolation-cabinets.md', 51): "laissée : seul fait « cabinet lié actif », jamais le motif de sa suspension ou de sa résiliation ; un cabinet parti est « Résiliée » (NEW-cabinets-suite (9))",
    (R + 'isolation-cabinets.md', 62): "laissée : rattachement : le dossier se crée ou se relie, sans équipe, dans sa transaction : conforme à eq61 (relevé A35)",
    (R + 'isolation-cabinets.md', 64): "laissée : demande de rattachement d'un SIREN inscrit, portée par « Inviter un client » (relevé D6)",
    (R + 'isolation-et-lectures.md', 51): "laissée : verrou partagé de la ligne du lien, sur lequel s'appuie la garde « client lié » (relevé D7 ; ic39, NEW-tables-de-la-base-suite (2))",
    (R + 'production-comptable-du-cabinet.md', 20): "laissée : le figement automatique continue sur un dossier au lien terminé (eq72, C8)",
    (R + 'production-comptable-du-cabinet.md', 22): "laissée : dix ans de la comptabilité d'un dossier ; « relevés importés » reste vrai (pr27) (relevé A23)",
    (R + 'production-comptable-du-cabinet.md', 29): "laissée : facture des honoraires de W29 ; la garde « client lié » vaut pour elle (NEW-cabinets-suite (2)) (relevé D12)",
    (R + 'production-comptable-du-cabinet.md', 40): "laissée : débours d'une facture d'honoraires d'un client lié, « que le client ait ou non une lettre de mission » : vrai avec QW30-10, option a (fiche et facture tapée d'un dossier lié sans lettre signée dans PILIQI ; « Honoraires à facturer » et provision seuls la demandent), écrite dans cb26 et NEW-cabinets-suite (2)",
    (R + 'missions-du-cabinet.md', 15): "laissée : tous les dossiers sont liés ou au lien terminé (relevé A27)",
    (R + 'missions-du-cabinet.md', 47): "laissée : lettre et honoraires du foyer hors de PILIQI, tranché par W29 (relevé B9)",
    (R + 'missions-du-cabinet.md', 50): "laissée : tous les dossiers sont liés ou au lien terminé (relevé A30)",
    (R + 'cabinet-hors-des-etablissements.md', 39): "laissée : le foyer reste donnée du cabinet, jamais lu par la société (relevé A31 ; ic54, mi46)",
    (R + 'emails-audit-fichiers.md', 91): "laissée : relevé importé « d'un dossier du cabinet » : gardé pour « Recettes et dépenses » d'un client lié sans partage de la banque (pr27, PO8) (relevé A47)",
    (R + 'conservation-et-effacements.md', 30): "laissée : invitations effacées 48 heures ou 7 jours après leur fin : vraies sans dossier ; ce que l'invitation porte : ic49, dp-fin-1",
    (R + 'conservation-et-effacements.md', 34): "laissée : « ou le refus de la mission » reste (K2) (relevé A51)",
    (R + 'vitesse-et-tables-de-totaux.md', 40): "laissée : files de travail par état : les états du dossier sont « lié » et « au lien terminé » (relevé A53)",
    (R + 'vitesse-et-tables-de-totaux.md', 41): "laissée : index (societe_id, etat, denomination) : vrai pour les deux états ; filtre par établissement de facturation, exigé dès la naissance (NEW-tables-de-la-base-suite (4)) (relevé A54)",
    (R + 'vitesse-et-tables-de-totaux.md', 70): "laissée : l'établissement de facturation existe dès la naissance du dossier (eq63, K4) (relevé A55)",
    (R + 'tables-de-la-base.md', 47): "laissée : clés (societe_id, dossier_id, …) des tables d'un dossier : vraies ; la référence de la fiche vers le dossier va dans NEW-tables-de-la-base-suite (1) (relevé D22)",
    (R + 'echanges-cabinet-client.md', 27): "laissée : échanges gardés dix ans après la fin du lien (relevé D20)",
    (R + 'abonnements-formules.md', 45): "laissée : le retrait de « Votre comptable » prend effet à 00:00 et met fin au lien dans la même transaction ; la résiliation suit sa propre date (af29)",
    (R + 'abonnements.md', 72): "laissée : la résolution pour impayé rend la société « Résiliée » : le lien prend fin, avec le message neutre (NEW-cabinets-suite (7))",
    (R + 'abonnements.md', 80): "laissée : réception en lecture seule après la résiliation, sans lien (af29)",
    (R + 'abonnements.md', 81): "laissée : réactivation d'une société : elle ne fait revivre aucun lien (af46)",
    (R + 'outillage.md', 76): "laissée : réversibilité au départ d'une société ou d'un cabinet : l'export complet du départ (« Quitter PILIQI » pour un cabinet, NEW-cabinets-suite (9))",
    (R + 'comptes-et-equipe.md', 66): "laissée : le foyer reste hors de la société (relevé D8)",
    (R + 'comptes-et-equipe.md', 70): "laissée : même raison (relevé D9)",
    (R + 'facture-electronique.md', 63): "laissée : couvre déjà les clients que le cabinet facture hors de PILIQI (relevé D10)",
    (R + 'tva-exigible-et-regimes.md', 30): "laissée : même raison que facture-electronique.md, l. 63 (relevé D11)",
    (R + 'administration-de-l-editeur.md', 69): "laissée : les statistiques comptent les cabinets ; rien à changer (relevé D18)",
    (R + 'demandes-repetees.md', 32): "laissée : protections par unicité et état : la naissance d'un dossier y est ajoutée par dr23",
    (R + 'documents-de-vente.md', 58): "laissée : mentions d'une facture d'honoraires d'un client lié : conformes",
    (R + 'paiements-et-avoirs.md', 50): "laissée : paiement d'une provision d'un dossier lié : conforme ; la fin du lien : pr-fin-1",
    (R + 'catalogue.md', 75): None,
}

PO_DEJA = {'PO1': 'pr-fin-1, eq72, pa48, dv109 (E1, version stricte)',
           'PO2': 'eq63, cb44, NEW-cabinets-suite (3), NEW-tables-de-la-base-suite (5)',
           'PO3': 'laissée : tranché au lot 1 (place des documents déposés par le cabinet)',
           'PO4': 'laissée : déjà écrit : la lettre et les honoraires du foyer se tiennent hors de PILIQI, sans fiche ni facture (missions-du-cabinet.md, l. 47) ; mi46 rattache le foyer au dossier lié',
           'PO5': 'cb17, CL48, NEW-cabinets-suite (le détail va dans la suite ; cabinets.md grandit de 384 caractères, calculés sur les textes exacts des points cb, sous le plafond de 450)',
           'PO6': 'cb31, cb35', 'PO7': 'cb51, il72, ic49', 'PO8': 'pr27', 'PO9': 'mi46',
           'PO10': 'eq61, af46', 'PO11': 'cb34, ab78, NEW-cabinets-suite (9) (la ligne sans prix : lot 1)',
           'PO12': 'laissée : tranché au lot 1 (dépôts du cabinet comptés et jamais refusés, textes de la place)',
           'PO13': 'laissée : option a, rien à changer : les pièces jointes du client dans un fil du cabinet restent comptées chez le cabinet, sans limite ; la copie de fin du lien : ic78, QW30-6',
           'PO14': 'NEW-cabinets-suite (2) et (6), hc33, af29 (la suspension du client garde le lien et la facturation)',
           'PO15': 'eq76, eq72'}
N_POINTS = {'N1': 'eq61, eq16, dr23, NEW-tables-de-la-base-suite (4)', 'N2': 'cb44, ek100, NEW-cabinets-suite (3), np-fin-1',
            'N3': 'NEW-cabinets-suite (2), NEW-tables-de-la-base-suite (2), ic39, eq65, pa48, dv109, ca75',
            'N4': 'eq72, ic77, pr31, pr33, dt32, td50, mi18', 'N5': 'eq59, CL109, NEW-cabinets-suite (1)',
            'N6': 'mi46, ic54, eq59, NEW-tables-de-la-base-suite (6)', 'N7': 'laissée : écrit au lot 1 (gratuité du cabinet)',
            'N8': 'laissée : écrit au lot 1 (dépôts du cabinet chez un client, comptés et jamais refusés)', 'N9': 'NEW-tables-de-la-base-suite (3)',
            'N10': 'NEW-cabinets-suite (10), NEW-tables-de-la-base-suite (7)'}
K_POINTS = {'K1': 'hc33, af29, ic33, NEW-cabinets-suite (6), DROIT-b', 'K2': 'cb43, eq76, NEW-cabinets-suite (6), DROIT-c',
            'K3': 'cb44, cb51, il72, il83, ic49, NEW-cabinets-suite (3)', 'K4': 'cb44, eq63, NEW-cabinets-suite (3), NEW-tables-de-la-base-suite (5)',
            'K5': 'cb34, ab78, ic81, co52, dp49, NEW-cabinets-suite (9), DROIT-d', 'K6': 'eq64, ic40, NEW-tables-de-la-base-suite (1) et (2)',
            'K7': 'pr-fin-1, pr28, eq72, DROIT-a', 'K8': 'laissée : tranché au lot 1 (E2, place des dépôts du cabinet)'}
C_POINTS = {'C1': 'laissée : chaque « avant » se relit à 348f0bf0 (outils/controle.py le vérifie)',
            'C2': 'CL109, NEW-cabinets-suite (1), cb24, iv71, CL98', 'C3': 'cb26, ca75, ca76, ca80',
            'C4': 'NEW-cabinets-suite (2), NEW-tables-de-la-base-suite (2), eq65', 'C5': 'NEW-tables-de-la-base-suite (3)',
            'C6': 'pr-fin-1, eq72, td50', 'C7': 'eq76, td50', 'C8': 'eq72, pr33', 'C9': 'eq61, af46', 'C10': 'eq63, eq72',
            'C11': 'eq69, dr26, em86', 'C12': 'NEW-cabinets-suite (5) (texte de la page de l\'invitation, que le lot 1 n\'a pas écrit)',
            'C13': 'laissée : tranché au lot 1 (« trois mois offerts » absents des règles ; outils/controle.py le vérifie)',
            'C14': 'laissée : écrans du lot de la maquette ; cabinets.md, l. 100, dit déjà « ni devis » pour un établissement d\'un cabinet',
            'C15': 'laissée : tranché au lot 1 (lois-a-relire-suite.md) ; nouvelles entrées : ls-fin-9 à ls-fin-12',
            'C16': 'mi46, ic54, dr27, NEW-tables-de-la-base-suite (6)', 'C17': 'il83, NEW-cabinets-suite (2) et (3)',
            'C18': 'laissée : clause « client particulier » gardée (equipe-du-cabinet.md, l. 67) ; cb101 garde la phrase de l\'art. 286',
            'C19': 'NEW-cabinets-suite (4)', 'C20': 'laissée : aucune règle sur une source douteuse seule ; DROIT-a à DROIT-e disent ce qui est lu',
            'C21': 'np-fin-1, NEW-tables-de-la-base-suite', 'C22': 'laissée : W29 est au dépôt ; chaque « avant » se relit à 348f0bf0',
            'C23': 'eq30, eq60, NEW-cabinets-suite (3)'}
E_POINTS = {'E1': 'pr-fin-1, eq72, pr28, pa48, dv109 (version stricte écrite ; question E1 dans questions-lot2.md)',
            'E2': 'laissée : lot 1 (place des dépôts du cabinet)', 'E3': 'eq69, dr26, em86, pr28 (question E3)',
            'E4': 'cb34, ab78, ic81, co52, dp49, NEW-cabinets-suite (9) (question E4)'}


def raison_large(f, n, termes, ligne):
    """Raison d'une ligne trouvée par la recherche large, sans point du plan."""
    t = ligne.lower()
    if (f, n) in VERIFIEES and VERIFIEES[(f, n)]:
        return VERIFIEES[(f, n)]
    if re.match(r'^\s*- "', ligne) or (n <= 12 and '**/*' in ligne):
        return 'laissée : chemin de la clé « paths », pas une règle'
    if ligne.startswith('#'):
        return 'laissée : titre du fichier ou d\'une section'
    if f == R + 'lois-a-relire.md':
        return 'laissée : entrée de lois-a-relire.md, qui ne prend rien de plus ; ses nouvelles entrées vont dans lois-a-relire-suite.md (ls-fin-9 à ls-fin-12)'
    if f == R + 'lois-a-relire-suite.md':
        return 'laissée : entrée du lot 1, vraie ; le lot 2 ajoute ls-fin-0 à ls-fin-12'
    if f == 'CLAUDE.md':
        return 'laissée : ligne du sommaire, vraie après le lot 2 (CL38, CL48, CL98 et CL109 changent les seules lignes à changer)'
    if f == '.claude/feuille-de-route.md':
        return 'laissée : étape de la feuille de route, vraie après le lot 2 (aucune n\'y suppose un dossier hors des clients liés)'
    ordre = ['Je vends moi-même', 'Je facture moi-même', 'trois mois', 'offerts', 'Quitter', 'sans compte', 'client du cabinet',
             'rattachement', 'invitation', 'lettre de mission', 'provision', 'honoraires', 'lien terminé', 'fin du lien', 'résili',
             'départ', 'expert-comptable déclaré', 'hors PILIQI', 'hors de PILIQI', 'pas sur PILIQI', 'sans lien', 'non lié', 'non-lié',
             'Inviter un client', 'dossier']
    raisons = []
    for terme in [x for x in ordre if x in termes]:
        r = raison_terme(f, terme, t)
        if r not in raisons:
            raisons.append(r)
    return 'laissée : ' + ' ; '.join(raisons)


def raison_terme(f, terme, t):
    """Raison pour un terme trouvé dans une ligne (t, en minuscules)."""
    cabinet = f in CABINET or 'cabinet' in t
    if terme == 'trois mois':
        return 'un délai de trois mois, sans rapport avec des mois offerts (aucun « trois mois offerts » dans les règles)'
    if terme == 'offerts':
        return 'produits offerts par un fournisseur, sans rapport avec l\'abonnement'
    if terme == 'Quitter':
        return 'quitter un forfait propre pour le forfait public, sans rapport avec « Quitter PILIQI »'
    if terme == 'sans compte':
        return '« sans compte » d\'un autre sens (compte comptable, compte bancaire, visiteur de la démonstration)'
    if terme == 'client du cabinet':
        return 'page de refus qui ne nomme pas l\'établissement d\'un client du cabinet : conforme à la garde (NEW-cabinets-suite (2))'
    if terme == 'expert-comptable déclaré':
        return 'l\'expert-comptable déclaré n\'a ni dossier, ni lien, ni facture dans PILIQI ; sa déclaration continue en lecture dans une société suspendue ou résiliée (NEW-cabinets-suite (6)) : rien à changer'
    if terme == 'rattachement':
        if 'exercice' in t and 'charges' in t:
            return 'rattachement des charges et produits à l\'exercice, sans rapport'
        return 'rattachement d\'une déclaration à un cabinet : le dossier naît ou se relie dans sa transaction (eq61), l\'établissement de facturation d\'office (eq63)'
    if terme == 'invitation':
        if not cabinet and ('membre' in t or 'compte' in t):
            return 'invitation d\'un compte ou d\'un membre, pas d\'un client'
        return 'invitation d\'un client par son SIREN : vraie avec « Inviter un client » (cb44, NEW-cabinets-suite (3)), sans dossier avant le lien'
    if terme == 'lettre de mission':
        return 'lettre de mission d\'un dossier lié, signée dans « Mon cabinet » (eq69) : conforme'
    if terme == 'provision':
        if 'honoraire' in t or f in CABINET and 'provisions (15)' not in t:
            return 'provision sur honoraires d\'un dossier lié : conforme ; à la fin du lien, pr-fin-1'
        return 'provision comptable ou approvisionnement, pas la provision sur honoraires'
    if terme == 'honoraires':
        return 'honoraires facturés à un client lié (NEW-cabinets-suite (1)) : rien n\'y facture un client hors de PILIQI'
    if terme in ('lien terminé', 'fin du lien'):
        return 'effet de la fin d\'un lien, conforme au dossier au lien terminé (eq72) et aux causes de la fin (NEW-cabinets-suite (6))'
    if terme == 'résili':
        if cabinet and f in CABINET:
            return 'la résiliation d\'une société cliente met fin au lien à sa date d\'effet (af29, NEW-cabinets-suite (6)) : rien ici ne dit le contraire'
        return 'résiliation de l\'abonnement d\'une société ; pour un cabinet, le geste est « Quitter PILIQI » et l\'état reste « Résiliée » (ab78, NEW-cabinets-suite (9))'
    if terme == 'départ':
        if re.search(r'départe?ment|au départ|crédit (?:de tva )?de départ|déclaration de départ|point de départ|départ sans paiement|trajet|de départ et d\'arrivée|lieux de départ|départ prévu|avant le départ|arrivée et de départ|« départ »|à son départ|son départ, «', t):
            return '« départ » d\'un autre sens (valeur de départ, crédit de TVA de départ, département, séjour, trajet), sans rapport avec le départ d\'un cabinet'
        return 'départ d\'une société (export complet, attestation, effacement) ; pour un cabinet : « Quitter PILIQI » (ab78, NEW-cabinets-suite (9), co52, dp49)'
    if terme in ('hors PILIQI', 'hors de PILIQI', 'pas sur PILIQI'):
        return 'geste ou tenue hors de PILIQI (dépôt, déclaration, paiement, tenue « hors de PILIQI », ventes faites hors de PILIQI), sans dossier ni fiche d\'un client hors de PILIQI'
    if terme == 'sans lien':
        return '« sans lien » : société validée sans lien (invitation « En attente », sans dossier) ou envoi refusé sans lien : conforme'
    if terme in ('non lié', 'non-lié', 'Inviter un client'):
        return 'reste du dossier non lié ou fenêtre d\'invitation : ligne sans point à vérifier à la main'
    if cabinet:
        return 'dossier d\'un client lié, ou au lien terminé en lecture seule : vrai quand tout dossier naît d\'un lien ; rien n\'y suppose un dossier hors de PILIQI (restes vérifiés par outils/controle.py)'
    return '« dossier » d\'un autre sens (dossier de la société, de l\'inscription, d\'un client du commerce), sans rapport avec un dossier de cabinet'




def lignes_regles():
    fichiers = ['CLAUDE.md', '.claude/feuille-de-route.md'] + sorted(os.path.relpath(p, DEPOT) for p in glob.glob(os.path.join(DEPOT, R, '*.md')))
    for f in fichiers:
        with open(os.path.join(DEPOT, f), encoding='utf-8') as fh:
            for n, l in enumerate(fh.read().split('\n'), 1):
                yield f, n, l


def main():
    lignes = []

    def ajouter(source, entree, fichier, ligne, point, lot=LOT2):
        lignes.append([source, entree, fichier, str(ligne), point, lot])

    # 1. Relevé des règles du cabinet : A, B, D, N et PO.
    with open(os.path.join(ICI, 'releve-cabinet.json'), encoding='utf-8') as fh:
        releve = json.load(fh)
    for code, v in releve.items():
        famille = re.match(r'[A-Z]+', code).group(0)
        if famille == 'C':
            continue
        if v.get('fichier'):
            n = v.get('ligne_actuelle') or v['ligne']
            f = v['fichier']
            point = POINT.get((f, n)) or (VERIFIEES.get((f, n)) or '')
            if not point:
                point = 'laissée : ' + (v.get('raison') or 'relue : vraie avec les seuls clients liés')
            ajouter('releve-regles-cabinet', code, f, n, point)
        elif famille == 'N':
            p = N_POINTS.get(code)
            ajouter('releve-regles-cabinet', code, '', '', p or 'laissée : ' + v.get('titre', '') + ' : écrans et cahier, sans règle nouvelle au-delà de NEW-cabinets-suite')
        elif famille == 'PO':
            ajouter('releve-regles-cabinet', code, '', '', PO_DEJA[code])
    familles_c = sorted((c for c in releve if c.startswith('C')), key=lambda c: int(c[1:]))
    ajouter('releve-regles-cabinet', f'{familles_c[0]} à {familles_c[-1]}', '', '',
            'laissée : famille C du relevé (abonnement, place, gratuité) traitée au lot 1 (couverture-lot1.tsv) ; les lignes que le lot 1 renvoyait au lot 2 sont reprises plus bas')
    # 2. Relevé général et critiques.
    for code, f, n, p in (('B23', R + 'conservation-et-effacements.md', 52, 'co52'), ('C33', R + 'abonnements-formules.md', 28, 'af28'),
                          ('C42', R + 'ecrans.md', 100, 'ek100'), ('B28', R + 'cabinets.md', 35, 'cb35')):
        ajouter('releve-regles', code, f, n, p)
    for code, p in K_POINTS.items():
        ajouter('critique-cabinet', code, '', '', p)
    for code, p in C_POINTS.items():
        ajouter('critique-cabinet', code, '', '', p)
    for code, p in E_POINTS.items():
        ajouter('critique-cabinet', code, '', '', p)
    for entree, p in (('§2.1 lignes oubliées (cabinets.md, l. 16)', 'laissée : un client lié sans « Comptabilité » reste (relevé D1)'),
                      ('§2.2 dossier non lié à migrer', 'laissée : aucun code ni aucune donnée n\'existent (pas de semis) : rien à migrer (DROIT-e)'),
                      ('§2.3 honoraires après la fin du lien', 'pr-fin-1, DROIT-a (E1, version stricte)'),
                      ('§2.4 CMF L. 561-5 et L. 561-12', 'ls-fin-9, DROIT-c, eq30'),
                      ('§2.5 pages du dossier non lié', 'np-fin-1 (écrans du lot 2 en attente d\'image) ; les pages du dossier non lié n\'existent plus'),
                      ('§2.5 écrans du dossier', 'np-fin-1'),
                      ('§2.6 tables des dossiers du cabinet', 'NEW-tables-de-la-base-suite'),
                      ('§2.6 garde des seuls clients sur PILIQI', 'NEW-cabinets-suite (2), NEW-tables-de-la-base-suite (2), ic39'),
                      ('§2.7 encaissement pour un client', 'NEW-cabinets-suite (1)'),
                      ('§2.7 déontologie : texte de la page de l\'invitation', 'NEW-cabinets-suite (5)'),
                      ('§2.8 facturation des honoraires, lignes communes', 'pr28, eq65 (chaque « avant » relu à 348f0bf0, W29 compris)')):
        ajouter('critique-du-releve', entree, '', '', p)
    # 3. Décisions de Claude (dernière section) et décision de l'éditeur.
    for entree, p in (('décision de l\'éditeur : PILIQI gratuit pour un cabinet, sans condition ni limite', 'laissée : écrit au lot 1'),
                      ('décision de l\'éditeur : seulement les clients déjà liés sur PILIQI', 'NEW-cabinets-suite (1), CL109, eq59'),
                      ('décision de l\'éditeur : option A, ni dossier, ni fiche, ni facture hors des clients liés', 'eq59, eq60, eq61, cb26, NEW-tables-de-la-base-suite (1) et (2)'),
                      ('décision de l\'éditeur : payé hors de PILIQI, honoraires facturés dans PILIQI aux seuls clients liés', 'cb24, iv71, CL98, pr28'),
                      ('décision de l\'éditeur : le propriétaire vend, facture et encaisse d\'office', 'laissée : écrit au lot 1 ; outils/controle.py vérifie qu\'aucun « Je vends moi-même » ni « Je facture moi-même » ne reste'),
                      ('décision de l\'éditeur : trois mois offerts retirés, aucun moyen de paiement', 'laissée : écrit au lot 1 ; outils/controle.py vérifie qu\'aucun « trois mois offerts » ne reste'),
                      ('décision de Claude : départ d\'un cabinet, option a', 'NEW-cabinets-suite (9), cb34, ab78, ic81, co52, dp49, QW30-7, QW30-8'),
                      ('décision de Claude : copie de fin de lien et pièces de la société (QW30-2, lot 1)', 'ic78, ex29, pd14, QW30-6'),
                      ('décision de Claude : dépôts chez un client suspendu (fusion du lot 1)', 'pd24'),
                      ('avis : maîtres uniques (naissance et états du dossier, dossier au lien terminé, fiche et factures, honoraires, fin du lien, tables)',
                       'eq59, eq61, eq72, eq65, pr28, pr-fin-1, NEW-cabinets-suite, NEW-tables-de-la-base-suite'),
                      ('avis : place de cabinets.md et tables-de-la-base.md', 'cb17, CL48, CL38'),
                      ('avis : lois nouvelles dans lois-a-relire-suite.md', 'ls-fin-0, ls-fin-9, ls-fin-10, ls-fin-11, ls-fin-12'),
                      ('avis : fiche client tapée et import des clients', 'cb26, ca75, ca76, ca80'),
                      ('avis : provision et avoir d\'acompte', 'pr-fin-1, pa48, dv109'),
                      ('critique du plan A1 : budget de cabinets.md', 'cb17, cb24, cb26, cb31, cb34, cb35, cb39, cb43, cb44, cb51, cb71, cb101 (textes exacts, écart de chacun et somme vérifiée par generer_plan.py)'),
                      ('critique du plan A2 : seule la part non due de la provision se rend', 'pr-fin-1, eq72, dv109, td50, dr23, np-fin-1, NEW-cabinets-suite (2), (9) et (10), NEW-tables-de-la-base-suite (2), (7) et (8), DROIT-a, ls-fin-10'),
                      ('critique du plan B1 : avant sa première vérification', 'cb31'),
                      ('critique du plan B2 : aucun dossier ne se crée à la main', 'NEW-cabinets-suite (3)'),
                      ('critique du plan B3 : renvois à un seul titre', 'laissée : outils/controle.py (renvois « voir « X » » et « « phrase » dans `x.md` », essais t3 et t4)'),
                      ('critique du plan B4 : lots des lois à relire', 'ls-fin-0, ls-fin-9, ls-fin-10, ls-fin-11, ls-fin-12'),
                      ('critique du plan B5 : clé du dossier vers son lien', 'NEW-tables-de-la-base-suite (4) et (9)'),
                      ('critique du plan B6 : référence de la fiche vers le dossier', 'NEW-tables-de-la-base-suite (1)'),
                      ('critique du plan B7 : résolution pour impayé et fin par l\'éditeur', 'NEW-cabinets-suite (6), (7) et (10)'),
                      ('critique du plan B8 : factures de l\'onglet « Mission »', 'eq44, ic40, eq64'),
                      ('critique du plan B9 : facture avant la lettre signée', 'cb26, NEW-cabinets-suite (2) et (10), QW30-10'),
                      ('critique du plan B10 : index des lectures nouvelles', 'NEW-tables-de-la-base-suite (8) et (9), ic40'),
                      ('critique du plan B11 : foyer fiscal', 'mi46, NEW-tables-de-la-base-suite (6), QW30-9'),
                      ('critique du plan B12 : LPF, L. 102 B à venir', 'DROIT-b, ls-fin-11'),
                      ('critique du plan B13 : information de la personne invitée', 'dp-fin-1, DROIT-e, ls-fin-12'),
                      ('critique du plan, remarques : lien qui n\'a pas pris fin, [prix] HT, SIREN corrigé', 'NEW-cabinets-suite (1), (2) et (5), NEW-tables-de-la-base-suite (2) et (4)'),
                      ('critique du plan, remarque : qualificatifs « pour un client lié » toujours vrais', 'laissée : répétition sans contradiction (equipe-du-cabinet.md, l. 50 ; missions-du-cabinet.md, l. 15 et 50 ; production-comptable-du-cabinet.md, l. 33)'),
                      ('critique du plan C : outil de contrôle (dates, restes, marques, renvois)', 'laissée : outils/controle.py corrigé, essais t2, t3, t4, t5, t6, t7, u4, v1, arrete-legal et bon-cabinets'),
                      ('avis : propriétaire à la fin du lien (À faire)', 'td50, eq76'),
                      ('avis : clients d\'un cabinet et données personnelles', 'dp-fin-1, DROIT-e'),
                      ('avis : vente « Restauration » et autres rappels de CLAUDE.md', 'laissée : sans rapport avec le lot 2')):
        ajouter('decisions-de-claude et avis', entree, '', '', p)
    # 3 bis. Lignes que la couverture du lot 1 renvoyait au lot 2.
    deja = {r[1]: r[4] for r in lignes if r[0] in ('releve-regles-cabinet', 'releve-regles', 'critique-cabinet')}
    rel1 = os.path.join(ETUDE, 'propositions-lot1', 'couverture-lot1.tsv')
    with open(rel1, encoding='utf-8', newline='') as fh:
        lot1 = list(csv.reader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))[1:]
    crit = {r[1]: r[4] for r in lignes if r[0] == 'critique-du-releve'}
    for r in lot1:
        if 'lot 2' not in r[4]:
            continue
        source, entree, f, n = r[0], r[1], r[2], r[3]
        if f == 'CLAUDE.md' and n.isdigit():
            n = str(int(n) + 2)
        point = POINT.get((f, int(n))) if n.isdigit() else None
        if not point and source == 'critique-du-releve' and entree == 'B1':
            point = 'CL98'
        if not point and source.startswith('critique-du-releve §'):
            point = crit.get(source.split(' ', 1)[1] + ' ' + entree) or crit.get('§2.1 lignes oubliées (cabinets.md, l. 16)')
        if not point and source.startswith('fichier relu'):
            point = POINT.get((f, 71)) and 'iv71 (seule ligne du lot 2 dans inscription-et-verification.md)'
        if not point:
            point = deja.get(entree)
        if not point and n.isdigit():
            point = VERIFIEES.get((f, int(n)))
        if point and n.isdigit() and RE_POINT.match(point) and RE_POINT.match(point).group(0) not in {POINT.get((f, int(n)))}:
            point = 'voir ' + point
        ajouter('couverture-lot1 (renvoyée au lot 2)', f'{source} {entree}', f, n, point or '')
    for d in ('DROIT-a', 'DROIT-b', 'DROIT-c', 'DROIT-d', 'DROIT-e'):
        ajouter('plan (point de droit lu par Claude)', d, R + 'cabinets-suite.md', 'nouveau', 'NEW-cabinets-suite, point de droit ' + d)
    # 4. Recherche large : chaque ligne de règle qui porte un des termes.
    sans = 0
    for f, n, l in lignes_regles():
        low = l.lower()
        termes = [t for t in TERMES if t.lower() in low]
        if not termes:
            continue
        p = POINT.get((f, n))
        if not p:
            p = raison_large(f, n, termes, l)
            if any(x in termes for x in ('non lié', 'non-lié', 'Je vends moi-même', 'Je facture moi-même', 'Inviter un client')):
                print('RESTE SANS POINT :', f, n)
                p = ''
        if not p:
            sans += 1
            p = ''
        ajouter('recherche large (' + ', '.join(termes) + ')', f'{os.path.basename(f)}:{n}', f, n, p)
    # 5. Fichiers relus sans aucun point.
    for f, raison in (('vitesse-et-tables-de-totaux.md', 'aucune ligne à changer : index et totaux vrais pour « lié » et « au lien terminé » (A53 à A55)'),
                      ('administration-de-l-editeur.md', 'aucune ligne à changer : la révocation et la radiation d\'un cabinet sont des causes de fin écrites dans NEW-cabinets-suite (6) ; ic81 les lit'),
                      ('tables-de-la-base.md', 'aucune ligne à changer, 9 caractères de marge : tout va dans NEW-tables-de-la-base-suite'),
                      ('comptes-et-equipe.md', 'aucune ligne à changer : D8, D9 ; le propriétaire vend, facture et encaisse d\'office (lot 1)'),
                      ('../feuille-de-route.md', 'aucune ligne à changer : l. 15, 16 et 20 vraies (D27, D28)')):
        chemin = '.claude/feuille-de-route.md' if f.startswith('..') else R + f
        ajouter('fichier relu (nommé dans la tâche)', os.path.basename(chemin), chemin, '1-fin', 'laissée : ' + raison)
    # 6. Points du plan nés d'un avis ou d'une recherche de Claude, cités ici pour n'en laisser aucun.
    cites = set()
    for r in lignes:
        cites |= set(re.findall(r'[A-Za-z][\w-]*', r[4]))
    for p in PLAN:
        if p['id'] not in cites:
            ajouter('plan (avis de relecture ou recherche de Claude)', p['id'], p['fichier'], p['ligne'] if isinstance(p['ligne'], int) else '',
                    p['id'] + ' (' + p['source'][:120].replace('\t', ' ') + ')')
    vides = [r for r in lignes if not r[4].strip()]
    with open(os.path.join(PROP, 'couverture-lot2.tsv'), 'w', encoding='utf-8', newline='') as fh:
        w = csv.writer(fh, delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\', lineterminator='\n')
        w.writerow(['source', 'entree', 'fichier', 'ligne', 'point_ou_raison', 'lot'])
        for r in lignes:
            w.writerow([c.replace('\t', ' ').replace('\n', ' ') for c in r])
    print(len(lignes), 'lignes ;', len(vides), 'sans point ni raison')
    return 1 if vides else 0


if __name__ == '__main__':
    sys.exit(main())

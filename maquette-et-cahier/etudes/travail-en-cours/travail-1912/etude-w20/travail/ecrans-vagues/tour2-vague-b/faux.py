"""Cas faux sur des copies des lots et des calculs : chaque cas doit faire monter une section de la porte."""
import json, os, re, shutil, subprocess, sys, copy
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
LOTS = W + 'lots/'
CALC = W + 'travail/ecrans-vagues/vague-b-outils/calculs-vague-b.json'
PORTE = W + 'verif/porte-vague-b.py'
EMP = '/tmp/claude-0/s/776445562285/scratchpad/verif-vague-b-2/porte/empreintes.json'
E = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/tour2-vague-b/faux-essai/'
NOMS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']

def charge():
    return {n: json.load(open(LOTS + n + '.json', encoding='utf-8')) for n in NOMS}, json.load(open(CALC, encoding='utf-8'))

def entree(lots, ident):
    for n in NOMS:
        for e in lots[n]['pages_a_corriger'] + lots[n]['ecrans_nouveaux']:
            if e['id'] == ident or (n + ' ' + e['id']) == ident:
                return n, e
    raise KeyError(ident)

def m1(l, c):  # bulle à un faux prix
    _, e = entree(l, 'WBa-C5'); e['html_doit_contenir'] = [{'texte': 'Chaque paiement réussi par un lien : 0,25 € HT pour PILIQI, en plus des frais de Stripe.'}]
def m2(l, c):  # ancienne formule dans un « doit apparaître »
    _, e = entree(l, 'WBa-C5'); e['doit_apparaitre'].append({'texte': 'la formule Simple'})
def m3(l, c):  # texte de la commission sur la page d'un lien de paiement d'un établissement
    _, e = entree(l, 'WBi-C14'); e['doit_apparaitre'].append({'texte': 'Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe.'})
def m4(l, c):  # texte de la place faux
    _, e = entree(l, 'WBa W30-PLACE-PLEINE'); e['doit_apparaitre'][0] = {'texte': '1,2 Go utilisés sur 1 Go inclus'} if isinstance(e['doit_apparaitre'][0], dict) else '1,2 Go utilisés sur 1 Go inclus'
def m5(l, c):  # ligne « Changé » qui cite une ligne vide
    _, e = entree(l, 'WBa-C5'); e['ligne_changee_proposee'] = ['Changé · Page « Abonnement » (developpement.md l. 35).']
def m6(l, c):  # montant hors des cas
    _, e = entree(l, 'WBa-C5'); e['doit_apparaitre'].append({'texte': '123,45 €'})
def m7(l, c):  # même page dans deux lots
    _, e = entree(l, 'WBa-C5'); f = copy.deepcopy(e); f['id'] = 'WBb-C99'; l['WBb']['pages_a_corriger'].append(f)
def m8(l, c):  # page de vague C (cabinet) entrée dans B
    _, e = entree(l, 'WBj-C3'); f = copy.deepcopy(e); f['id'] = 'WBj-C99'; f['chemin'] = 'images-module-03/E3.13-a-traiter-changement-de-reglage-fiscal.html'
    f['doit_disparaitre'] = []; f['doit_apparaitre'] = []; f['bande_doit_disparaitre'] = []; f['bande_doit_apparaitre'] = []; f['deja_sur_la_page'] = []; f['html_doit_contenir'] = []
    l['WBj']['pages_a_corriger'].append(f)
def m9(l, c):  # variante figée oubliée (ôtée de figees et des exclus)
    _, e = entree(l, 'WBi-C11'); e['figees'] = []
    l['WBi']['exclus'] = [x for x in l['WBi']['exclus'] if x['chemin'] != 'images-module-05/E5.4-liste-achats.html']
def m10(l, c):  # cas de calcul faux
    for x in c['cas']:
        if x['cas'] == 'ME-DEC': x['ht'] = '256,00 €'
def m11(l, c):  # menu cible sans « Caisse » en tête
    _, e = entree(l, 'WBf-C2'); e['menu_cible'] = [x for x in e['menu_cible'] if x != 'Caisse']
def m12(l, c):  # « doit disparaître » absent de la page
    _, e = entree(l, 'WBa-C5'); e['doit_disparaitre'].append({'texte': 'Texte qui ne se trouve sur aucune page'})
def m13(l, c):  # écran nouveau sans état vide
    _, e = entree(l, 'WBa W30-PLACE-PLEINE'); e['etats'].pop('vide')
def m14(l, c):  # écran nouveau vu par un cabinet
    _, e = entree(l, 'WBa W30-PLACE-PLEINE'); e['compte'] = 'Comptable · Cabinet Exemple'
def m15(l, c):  # chiffres de la place dans le panneau d'un établissement
    _, e = entree(l, 'WBi-C11'); e['doit_apparaitre'].append({'texte': 'Il reste 0 Mo ; cet envoi pèse 4,2 Mo.'})
def m16(l, c):  # texte de la page « Paiement en ligne » sur la page « Abonnement »
    _, e = entree(l, 'WBa-C5'); e['doit_apparaitre'].append({'texte': 'Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT et TVA), en plus des frais de Stripe.'})
def m17(l, c):  # prix fictif annoncé faux
    for x in c['cas']:
        if x['cas'] == 'ME-PRIX-FICTIF': x['ht'] = '250,00 €'
def m18(l, c):  # bulle au prix public sur la page de Logistique Rivage (commission à 0 €)
    _, e = entree(l, 'WBb-C8'); e['html_doit_contenir'] = [{'texte': 'Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe.'}]
def m19(l, c):  # « Paiement par lien » vendu 20 €
    _, e = entree(l, 'WBa-C5'); e['doit_apparaitre'].append({'texte': 'Paiement par lien · 20,00 € HT par mois'})
def m20(l, c):  # page vivante de B ôtée de tous les lots
    _, e = entree(l, 'WBa-C5'); l['WBa']['pages_a_corriger'] = [x for x in l['WBa']['pages_a_corriger'] if x['id'] != 'WBa-C5']

CAS = [m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15, m16, m17, m18, m19, m20]
def m21(l, c):  # nombre négatif de place restante
    _, e = entree(l, 'WBa W30-PLACE-PLEINE'); e['doit_apparaitre'][1] = '-0,2 Go restant'
def m22(l, c):  # somme retenue de métropole fausse sur la page « Paiement en ligne »
    _, e = entree(l, 'WBf-C13')
    for x in e['doit_apparaitre']:
        if x['texte'].startswith('Chaque paiement réussi : 0,24'): x['texte'] = x['texte'].replace('0,24 €', '0,22 €')
def m23(l, c):  # trop retenu faux
    _, e = entree(l, 'WBa W30-TROP-RETENU'); e['doit_apparaitre'] = ["0,04 € de commissions retenues en trop vous seront rendus par l'éditeur."]
def m24(l, c):  # montant sur la fiche d'une société vue par l'éditeur
    _, e = entree(l, 'WBh-C11'); e['doit_apparaitre'].append({'texte': '255,00 €'})
def m25(l, c):  # plafond faux
    _, e = entree(l, 'WBa-C9'); e['doit_apparaitre'].append({'texte': 'Plafond de 78 € HT par mois'})
def m26(l, c):  # place à 80 % fausse
    _, e = entree(l, 'WBa C26'); e['doit_apparaitre'][0] = "Vos documents déposés occupent 812 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s'efface."
def m27(l, c):  # texte de la case de connexion faux
    _, e = entree(l, 'WBf W30-CASE-COCHEE'); e['doit_apparaitre'] = ["J'accepte que Stripe retienne pour PILIQI 0,20 € HT sur chaque paiement."]
CAS += [m21, m22, m23, m24, m25, m26, m27]
choix = sys.argv[1:] or [f.__name__ for f in CAS]
for f in CAS:
    if f.__name__ not in choix: continue
    d = E + f.__name__ + '/'
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d + 'lots')
    l, c = charge(); f(l, c)
    for n in NOMS: json.dump(l[n], open(d + 'lots/' + n + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for x in os.listdir(LOTS):
        if not x.startswith('WB') or x.endswith('.json') and x[:-5] in NOMS: continue
    json.dump(c, open(d + 'calculs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    shutil.copy(EMP, d + 'empreintes.json')
    r = subprocess.run(['python3', '-I', PORTE, '--lots', d + 'lots', '--calculs', d + 'calculs.json', '--sortie', d + 'o.txt', '--empreintes', d + 'empreintes.json'], capture_output=True, text=True, timeout=300)
    s = re.findall(r'== ([A-E])\. [^:]*: (\d+) probl', r.stdout)
    print(f.__name__, (f.__doc__ or ''), dict(s), 'code', r.returncode, flush=True)

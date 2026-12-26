import json, os, re
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
lot = json.load(open(W + '/lots/WBf.json', encoding='utf-8'))
MENU = '« Caisse » en tête de « Ventes » ; '
COM = 'commission dite (0,22 € TTC retenus par Stripe), « ne prend rien dessus » ôté'
R0 = 'ecrans.md l. 96 ; commission-paiement-en-ligne.md l. 28'
ETAT = {'a-reconnecter': 'compte à reconnecter', 'branche': 'compte connecté', 'coupe-d-office': 'compte coupé d’office',
        'coupe': 'compte coupé', 'en-attente-de-verification': 'compte à compléter chez Stripe', 'en-erreur': 'compte en erreur',
        'non-branche': 'compte non connecté', 'poste-reconnu': 'poste reconnu', 'societe-suspendue': 'société suspendue',
        'versements': 'versements', 'notifications-vide': 'aucune notification', 'notifications': 'notifications',
        'fenetre-brancher-le-compte': 'fenêtre de connexion', 'fenetre-brancher-titulaire-refuse': 'titulaire refusé',
        'fenetre-changer-le-secret': 'changer le secret', 'fenetre-couper-le-compte': 'couper le compte',
        'fenetre-double-authentification': 'double authentification', 'debranche': 'compte débranché',
        'vue-du-responsable': 'vu par le responsable', 'paiement-en-ligne-compte-de-la-societe': 'compte de la société'}
lignes, chemins = [], []


def ligne(i, chemin, titre, compte, sorte, montre, regles):
    d, p = os.path.split(chemin)
    lignes.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (i, d, p[:-5], titre, compte, sorte, montre, regles))


for e in lot['pages_a_corriger']:
    c = e['chemin']
    if e['sorte'] == 'index':
        ligne(e['id'], c, 'Index du module 23', '—', 'index', 'vignettes des trois écrans nouveaux',
              'commission-paiement-en-ligne.md l. 38')
        chemins.append(c)
        continue
    cle = re.sub(r'^.*?N23\.\d+-', '', os.path.basename(c)[:-5])
    cle = re.sub(r'^compte-(?!de-la)', '', cle)
    titre = 'Paiement en ligne · ' + ETAT[cle]
    if e['id'] in ('WBf-C19', 'WBf-C20'):
        montre = MENU + COM + ' ; colonnes « Frais de Stripe » et « Commission de PILIQI » ; à 390 px, une carte par versement'
        regles = R0 + ' ; integrations-et-paiement-en-ligne.md l. 48'
    elif e['id'] in ('WBf-C25', 'WBf-C26'):
        montre = MENU + 'case de la commission décochée, « Continuer vers Stripe » grisé, « ne prend rien dessus » ôté'
        regles = 'commission-paiement-en-ligne.md l. 28 ; integrations-et-paiement-en-ligne.md l. 31'
    elif e['id'] == 'WBf-C36':
        montre, regles = COM, R0
    else:
        montre, regles = MENU + COM, R0
        if e['id'] in ('WBf-C23', 'WBf-C24'):
            montre += ' ; à 390 px, une carte par notification'
    ligne(e['id'], c, titre, e['who'], 'page corrigée' if e['sorte'] == 'page vivante' else 'variante corrigée', montre, regles)
    chemins.append(c)
    chemins += [c[:-5] + '-%s-%d.webp' % (t, w) for t in ('clair', 'sombre') for w in (1280, 390)]

MONTRE = {'W30-PEL-SANS-TVA': ('Paiement en ligne · sans TVA (Cayenne)', 'Commission dite sans TVA ; compte Stripe de la société',
                               'commission-paiement-en-ligne.md l. 28 ; ecrans.md l. 96'),
          'W30-PEL-ZERO': ('Paiement en ligne · sans commission', '« Aucune commission pour PILIQI. » (forfait propre à 0 €)',
                           'commission-paiement-en-ligne.md l. 28 ; commission-paiement-en-ligne.md l. 27'),
          'W30-CASE-COCHEE': ('Connexion Stripe · case cochée', 'Case cochée, bouton vers Stripe actif',
                              'commission-paiement-en-ligne.md l. 28 ; integrations-et-paiement-en-ligne.md l. 31')}
for x in lot['ecrans_nouveaux']:
    c = x['chemin']
    t, m, r = MONTRE[x['id']]
    ligne(x['id'], c, t, x['compte'], 'écran nouveau', m, r)
    chemins.append(c)
    chemins += [c[:-5] + '-%s-%d.webp' % (t_, w) for t_ in ('clair', 'sombre') for w in (1280, 390)]

lisez = 'images-module-1d/LISEZMOI-ECH-WBf.md'
texte = ('# Lot WBf (vague B) : « Paiement en ligne » de l’établissement\n\n'
         'La page dit la commission de PILIQI sur chaque paiement réussi par un lien, la fenêtre de connexion demande de l’accepter, '
         'et « Caisse » revient en tête de « Ventes » dans le menu du propriétaire. Montants des versements : questions.md Q56.\n\n'
         '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n'
         + '\n'.join(lignes) + '\n')
open(EC + lisez, 'w', encoding='utf-8').write(texte)
chemins.append(lisez)
manque = [c for c in chemins if not os.path.isfile(EC + c)]
assert not manque, manque
assert len(chemins) == len(set(chemins))
open(W + '/travail/vague-b-dessin/WBf-a-commiter.txt', 'w', encoding='utf-8').write(
    ''.join('maquette-et-cahier/en-cours/%s\n' % c for c in chemins))
print(len(lignes), 'lignes ;', len(chemins), 'chemins')

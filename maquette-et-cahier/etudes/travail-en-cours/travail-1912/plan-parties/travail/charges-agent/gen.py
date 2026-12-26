import json, re, sys, collections
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
d = json.load(open(f'{P}/donnees/parties/societe/charges.ecrans.json', encoding='utf-8'))
MOIS = {'Janv.','Févr.','Mars','Avr.','Mai','Juin','Juil.','Août','Sept.','Oct.','Nov.','Déc.'}
ONGLETS = {'Synthèse','Fiche','Dossiers','Mission','Pièces','Écritures','Comptes','Banque','Contrôles','TVA','Ventes et achats','Juridique','Paie et DSN','Conseil et IS','Charges'}
PROFIL = {'Changer le mot de passe','Confirmer','Afficher le mot de passe','Changer d’adresse','Changer d’application','Déconnecter','Déconnecter tous les autres appareils','Générer de nouveaux codes','Retirer'}
def code(e, b):
    l, z = b['libelle'], b['zone'][0]
    c = e['code']
    if l == '(sans libellé)': return 'A1'
    if l in MOIS: return 'A2'
    if z == 'f' and l in ('Fermer', 'Annuler'): return 'A3'
    if l in ('Ajouter un autre taux', 'Retirer cette ligne'): return 'A4'
    if l in ('Ajouter une charge', '·') or l.startswith('Ajouter une chargeLa pièce'): return 'O1'
    if l == 'Écrire les chiffres': return 'O2'
    if l == 'Modifier': return 'O3'
    if l == 'Supprimer' and z == 'c': return 'O4'
    if l in ('Corriger avec un motif',) or (l == 'Corriger' and z == 'c'): return 'O5'
    if l == 'Corriger' and z == 'f':
        return 'O5' if (c == 'E20.6' or 'Fenêtre corriger' in b['cible']) else 'E6'
    if l == 'Renvoyer au client': return 'O6' if z == 'c' else 'E5'
    if l == 'Autres gestes': return 'O7'
    if l == 'Reprendre ce mois-ci': return 'O8'
    if l == 'Ajouter un avoir': return 'O9'
    if l == 'Types de charge': return 'O10'
    if l == 'Ajouter un type': return 'O11'
    if l == 'Supprimer un type': return 'O12'
    if l in ('Déposer une note de frais', 'Remplacer la pièce'): return 'O13'
    if l == 'Ajouter un trajet': return 'O14'
    if l == 'Ajouter un véhicule': return 'O15'
    if l in ('✓', '✓3', '!', '◦', '↩'): return 'L1'
    if l.startswith('Voir la pièce :') or l in ('carte-grise-208.pdf', 'FE-27-4410.xml'): return 'L2'
    if l == 'Télécharger': return 'L3'
    if l == 'Voir les charges à valider': return 'L4'
    if l in ('Voir la facture reçue', 'Facture reçue d’origine'): return 'L5'
    if l in ('Prorata de déduction', 'Saisir le prévisionnel'): return 'L6'
    if l in ONGLETS: return 'L7'
    if l == 'Ouvrir PILIQI': return 'L8'
    if l in PROFIL or (l == 'Enregistrer' and z == 'c'): return 'L9'
    if l.startswith('Enregistrer (à valider'): return 'E1'
    if l == 'Ajouter la charge': return 'E2'
    if l in ('Enregistrer les chiffres',) or (l == 'Enregistrer' and z == 'f'): return 'E3'
    if l in ('Valider', 'Valider les 3 charges'): return 'E4'
    if l in ('Supprimer', 'Supprimer la charge') and z == 'f':
        return 'E9' if c == 'E9.7' else 'E7'
    if l == 'Reprendre': return 'E8'
    if l in ('Ajouter le type', 'Archiver'): return 'E9'
    if l == 'Déposer la note': return 'E10'
    if l == 'Déposer le trajet': return 'E11'
    if l == 'Ajouter le véhicule': return 'E12'
    return None
ORDRE = ['A1','A2','A3','A4'] + [f'O{i}' for i in range(1,16)] + [f'L{i}' for i in range(1,10)] + [f'E{i}' for i in range(1,13)]
tot = 0; zc = collections.Counter(); parcode = collections.Counter(); manq = []
lignes = []
for e in d['ecrans']:
    c = e['code']; cnt = collections.Counter()
    for b in e['boutons']:
        g = code(e, b)
        if g is None: manq.append((c, b['libelle'], b['zone'])); continue
        cnt[g] += 1; parcode[g] += 1; zc[b['zone'][0]] += 1; tot += 1
    noms = []
    for p in e['pages']:
        n = p['chemin'].split('/')[-1][:-5]
        n = re.sub('^(images-module-[0-9a-z]+-)?' + re.escape(c) + '-', '', n)
        noms.append(n)
    # regroupe avant / après
    vus = []
    for n in noms:
        if n.endswith('-apres') and n[:-6] in noms: continue
        vus.append(n + (' (avant, après)' if n + '-apres' in noms else ''))
    s = sum(cnt.values())
    bt = ', '.join(f'{g}×{cnt[g]}' if cnt[g] > 1 else g for g in ORDRE if cnt[g]) or 'aucun'
    lignes.append((c, len(e['pages']), vus, s, bt))
if manq:
    print('NON RANGÉS', manq); sys.exit(1)
print('total', tot, dict(zc), 'pages', sum(l[1] for l in lignes))
print('par geste', ', '.join(f'{g} {parcode[g]}' for g in ORDRE))
json.dump({'lignes': lignes, 'parcode': parcode, 'tot': tot, 'zones': zc}, open(f'{P}/travail/charges-agent/gen.json', 'w', encoding='utf-8'), ensure_ascii=False)

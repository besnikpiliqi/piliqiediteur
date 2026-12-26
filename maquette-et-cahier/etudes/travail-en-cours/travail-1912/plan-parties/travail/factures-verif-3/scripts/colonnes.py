import re, os
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
O = P + '/travail/factures-correction-2/avant-origine'
S = P + '/sortie/etablissement'
def lire(d, noms):
    return '\n'.join(open(f'{d}/{n}', encoding='utf-8').read() for n in noms if os.path.exists(f'{d}/{n}'))
orig = lire(O, ['factures.md','factures.ecrans.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md'])
cur = lire(S, ['factures.md','factures.ecrans.md','factures.ecrans-2.md','factures.donnees.md','factures.donnees-2.md','factures.donnees-3.md','factures.donnees-4.md'])
TABLES = ['sequences_documents','factures','lignes_facture','preuves_operation','annulations_preuve_operation','bordereaux_detaxe','tickets_bordereau_detaxe','annulations_bordereau_detaxe','visas_detaxe','totaux_ventes_jour','totaux_ventes_taux_jour','totaux_produits_jour','totaux_clients_jour']
def fiches(t):
    r = {}
    for m in re.finditer(r'(?m)^### `?([a-z_]+)`?( \(proposée\))?\s*\n(.*?)(?=^#{2,3} |\Z)', t, re.S):
        if m.group(1) in TABLES:
            r[m.group(1)] = m.group(3)
    return r
def colonnes(fiche):
    cols = {}
    for l in fiche.split('\n'):
        if l.startswith('| ') and not l.startswith('|---') and not re.match(r'^\| (Colonne|Colonnes|Nom) ', l):
            cell = l.split('|')[1]
            for c in re.findall(r'[a-z][a-z0-9_]*\*?', cell.replace('`','')):
                cols[c] = l
    return cols
fo, fc = fiches(orig), fiches(cur)
for t in TABLES:
    co, cc = colonnes(fo.get(t, '')), colonnes(fc.get(t, ''))
    print(f'== {t}: origine {len(co)} colonnes, actuel {len(cc)}')
    for c in co:
        if c not in cc: print('   DISPARUE', c, '|', co[c][:200])
    for c in cc:
        if c not in co: print('   NOUVELLE', c, '|', cc[c][:160])
    # lignes de la fiche (hors colonnes) : puces de premier niveau
    def puces(f):
        return [re.sub(r'\s+', ' ', l.strip()) for l in f.split('\n') if re.match(r'^\s*- ', l)]
    po, pc = puces(fo.get(t, '')), puces(fc.get(t, ''))
    def tete(l): return l.split(':')[0][:60]
    to = [tete(l) for l in po]; tc = [tete(l) for l in pc]
    for x in to:
        if x not in tc: print('   PUCE (tête) DISPARUE', x)

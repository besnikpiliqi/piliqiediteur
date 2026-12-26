#!/usr/bin/env python3
"""Brouillon du fichier de chaque partie : python3 -I outils/partie_brouillon.py [--forcer] [partie…]
Tiré du découpage (donnees/parties.json, regles-par-partie.tsv), des écrans et de leurs boutons (donnees/parties/*.ecrans.json)
et des tables (donnees/tables-canon.tsv, tables/<table>.md). Écrit plan/<espace>/<partie>.md. Reste à dire, à la main : ce que fait
chaque bouton qui enregistre, les tables qu'il écrit et la ligne de sa règle. Un fichier sans « À DIRE » ne se réécrit qu'avec
--forcer, en gardant ce qui y est déjà dit : boutons, « Sans effet », « Tâches », « Points ouverts » et description."""
import collections, csv, json, os, re, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = P + '/donnees/'
FORCER = '--forcer' in sys.argv; CHOIX = [a for a in sys.argv[1:] if not a.startswith('--')]
tsv = lambda f: list(csv.DictReader(open(D + f, encoding='utf-8'), delimiter='\t'))
parties = json.load(open(D + 'parties.json', encoding='utf-8'))['parties']
canon = tsv('tables-canon.tsv'); regles = collections.defaultdict(list)
for r in tsv('regles-par-partie.tsv'): regles[r['partie']].append(r['id'])
ENREGISTRE = re.compile(r"^(?:« )?(Enregistrer|Valider|Créer|Émettre|Ajouter|Supprimer|Retirer|Envoyer|Confirmer|Noter|Clore|Clôturer|"
    r"Ouvrir la caisse|Fermer (?:la|ma|l’|cet)|Rouvrir|Céder|Suspendre|Réactiver|Rembourser|Encaisser|Payer|Régler|Importer|Exporter|Télécharger|Préparer|"
    r"Déposer|Transmettre|Télétransmettre|Accepter|Refuser|Signer|Marquer|Déclarer|Lettrer|Rapprocher|Joindre|Affecter|Attribuer|"
    r"Transformer|Dupliquer|Demander|Relancer|Inviter|Désigner|Proposer|Reprendre|Changer|Modifier|Corriger|Connecter|Déconnecter|"
    r"Activer|Désactiver|Appliquer|Vendre|Terminer|Garder|Se connecter|Mettre|Poser|Répondre|Publier|Approuver|Rejeter|Verser|"
    r"Imputer|Constater|Générer|Figer|Libérer|Révoquer|Transférer|Réinitialiser|Restaurer|Vérifier|Inscrire|Réceptionner|Recevoir|"
    r"Prolonger|Limiter|Lever|Anonymiser|Effacer|Passer|Résilier|Quitter|Renvoyer|Annuler .+|Je |J’|"
    r"Abandonner|Annoncer|Archiver|Arrêter|Catégoriser|Certifier|Choisir|Classer|Compléter|Composer|Comptabiliser|Compter|Contester|"
    r"Continuer|Contre-passer|Couper|Déclasser|Délettrer|Déplacer|Détacher|Donner|Extourner|Facturer|Faire |Fixer|Indiquer|Justifier|"
    r"Lire au|Lire et signer|L’inviter|Monter|Descendre|Remonter|Nommer|Opter|Partager|Prendre|Produire|Programmer|Présenter le livre|Prévenir|Rappeler|"
    r"Rattacher|Recalculer|Recommencer|Reconnaître|Reconnecter|Redemander|Redonner|Redéposer|Remettre|Remplacer|Rendre|Renommer|Renoncer|"
    r"Repartir|Restituer|Retourner|Retransmettre|Revenir au (?:modèle|paiement)|Revérifier|Régulariser|Réintégrer|Réserver|Saisir|Sauvegarder|"
    r"Signaler|Sortir ou|Utiliser|Viser|Écrire|Émettre|Brancher|Débrancher|Imprimer|Copier|Accorder|Bloquer|Débloquer|Nouveau code|Nouvelle version)")
SANS = re.compile(r'^(Annuler|Fermer|Retour|Voir|Ouvrir|\(sans libellé\)|×|⋯)$')
ENTETE = '| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |'


def court(t, n=110):
    t = re.sub(r'\s+', ' ', t or '').replace('|', '/').strip()
    return t if len(t) <= n else t[:n - 1].rstrip() + '…'


def gestes_et_liens(ecrans, pid):
    """Boutons qui enregistrent, un par libellé, et boutons qui mènent à une autre partie."""
    g, mene, ouvre = collections.OrderedDict(), collections.defaultdict(set), collections.OrderedDict()
    for e in ecrans:
        for b in e['boutons']:
            lib = court(b['libelle'], 90)
            if b['partie_cible'] and b['partie_cible'] not in (pid, '?'): mene[b['partie_cible']].add(lib)
            if SANS.match(lib): continue
            if ENREGISTRE.match(lib):
                x = g.setdefault(lib, [set(), '']); x[0].add(e['code'])
                if b['sorte'] == 'mène à' and b['cible'] and not x[1]: x[1] = b['cible']
            elif b['sorte'] in ('mène à', 'affiche') and b['partie_cible'] in (pid, ''):
                ouvre.setdefault(lib, (e['code'], b['cible']))
    return g, mene, ouvre


def deja_dit(dest):
    if not os.path.exists(dest): return {}, '', '', {}
    s = open(dest, encoding='utf-8').read(); d = {}
    for l in s.split('\n'):
        c = re.split(r'(?<!\\)\|', l)[1:-1]
        if len(c) == 5 and 'À DIRE' not in l and not l.startswith(('| Bouton', '| ---')): d[c[0].strip()] = [x.strip() for x in c[2:]]
    sec = lambda t: (re.search(rf'(\n{t}\n.*?)(?=\n## )', s, re.S) or ['', ''])[1]
    tete = re.search(r'\n---\n\n# [^\n]*\n\n(.*?)(?=\n## Boutons qui enregistrent)', s, re.S)
    return d, sec('### Sans effet'), sec('## Tâches'), {'tete': tete[1] if tete else '', 'ouverts': sec('## Points ouverts'), 'finie': 'À DIRE' not in s or bool(d)}


def ecrire(pid, p):
    if os.path.exists(P + '/travail/en-cours-' + pid.replace('/', '-')): return 'fini'      # un agent y travaille
    dest = f'{P}/plan/{pid}.md'
    if os.path.exists(dest) and 'À DIRE' not in open(dest, encoding='utf-8').read() and not FORCER: return 'fini'
    dit, sans, taches, garde = deja_dit(dest); f = f'{D}parties/{pid}.ecrans.json'
    ecrans = json.load(open(f, encoding='utf-8'))['ecrans'] if os.path.exists(f) else []
    tables = [t['table'] for t in canon if t['partie'] == pid]; g, mene, ouvre = gestes_et_liens(ecrans, pid)
    o = ['---', 'paths:'] + [f'  - "{x}"' for x in p.get('paths', [])] + ['---', '', '# ' + p['titre'], '', p.get('description', '').strip(), '',
         '## Boutons qui l’ouvrent', ''] + [f"- « {b['libelle']} » ({b.get('sorte', '')}) : {court(b.get('comptes', ''), 400)}" for b in p.get('boutons', [])]
    if garde.get('finie') and garde['tete']: o = o[:o.index('# ' + p['titre'])] + ['# ' + p['titre'], ''] + garde['tete'].rstrip('\n').split('\n')
    o += ['', '## Boutons qui enregistrent', '', ENTETE, '| --- | --- | --- | --- | --- |']
    for lib, (codes, cible) in g.items():
        if f'- {lib}\n' in sans + '\n': continue
        c = dit.get(lib) or ['À DIRE' + (f' (ouvre {court(cible, 70)})' if cible else ''), 'À DIRE', 'À DIRE']
        o.append(f"| {lib} | {', '.join(sorted(codes))} | {' | '.join(c)} |")
    for lib, c in dit.items():      # lignes « Enregistrer (tarif) » ajoutées à la main
        if lib not in g and lib.split(' (')[0] in g: o.append(f"| {lib} | {', '.join(sorted(g[lib.split(' (')[0]][0]))} | {' | '.join(c)} |")
    if sans: o += sans.rstrip('\n').split('\n')
    if taches: o += taches.rstrip('\n').split('\n')
    o += ['', '## Écrans', '', '| Écran | Pages de la maquette | Ce qu’il montre |', '| --- | --- | --- |']
    for e in ecrans:
        pages = ', '.join('`' + x['chemin'].replace('en-cours/', '').replace('.html', '') + '`' for x in e['pages'])
        o.append(f"| {e['code']} | {pages} | {court(' ; '.join(e['page'].get('intitules', [])[:8]), 200)} |")
    o += ['', '## Boutons qui ouvrent', ''] + [f"- « {l} » ({c}){' : ' + court(t, 90) if t else ''}" for l, (c, t) in ouvre.items()]
    o += ['', '## Mène à', ''] + [f"- `{k}` : {', '.join('« ' + x + ' »' for x in sorted(v)[:8])}{' …' if len(v) > 8 else ''}" for k, v in sorted(mene.items())]
    role = lambda t: re.search(r'^- Rôle : (.+)$', open(f'{P}/tables/{t}.md', encoding='utf-8').read(), re.M)[1]
    o += ['', '## Tables', ''] + ([f'- `{t}` : {role(t)}' for t in tables] or ['- Aucune à elle.'])
    o += ['', '## Lot', '', '- ' + (', '.join(p.get('lots', [])) or 'aucun'), '', '## Fichiers communs', '',
          '- ' + (', '.join('`' + c + '`' for c in p.get('communs', [])) or 'aucun'), *(garde.get('ouverts', '').rstrip('\n').split('\n') if garde.get('ouverts') else []), '', '## Règles', '', '<!-- RÈGLES -->', *regles.get(pid, []), '']
    os.makedirs(os.path.dirname(dest), exist_ok=True); open(dest, 'w', encoding='utf-8').write('\n'.join(o)); return sum(lib not in dit for lib in g)


if __name__ == '__main__':
    tot = collections.Counter()
    for pid, p in parties.items():
        if (p.get('_commun') and not p.get('boutons')) or (CHOIX and pid not in CHOIX): continue
        r = ecrire(pid, p); tot['finies' if r == 'fini' else 'brouillons'] += 1; tot['boutons à dire'] += 0 if r == 'fini' else r
    print(dict(tot))

import html, json, os, re, shutil
ICI = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(ICI, '..', 'maquette', 'maquette-et-cahier', 'en-cours')
e = lambda t: html.escape(t, quote=True)
os.makedirs(os.path.join(ICI, 'img'), exist_ok=True)
fichiers = {}
LOTS = 'abcdefghijklmnopqr'
TITRES = {
 'a': 'Comptes, équipe et accès', 'b': 'Ventes et documents', 'c': 'Clients, catalogue et fiches',
 'd': 'Caisse et clôtures', 'e': 'Achats et stock', 'f': 'Charges, TVA et déclarations',
 'g': 'Comptabilité et banque', 'h': 'Espace du cabinet', 'i': 'Production du cabinet',
 'j': 'Échanges et messagerie', 'k': 'Commandes, paiements et factures répétées', 'l': 'Paramètres et réglages',
 'm': 'Abonnement et formules', 'n': 'Connexion et sécurité', 'o': 'Données personnelles et audit',
 'p': 'Espace de l’éditeur', 'q': 'Raccord des galeries et corrections', 'r': 'Derniers écrans et accords de données'}

def lignes(lot):
    f = os.path.join(EC, 'images-module-1d', 'LISEZMOI-ECH-W20%s.md' % lot)
    if not os.path.exists(f):
        return []
    out = []
    for l in open(f, encoding='utf-8'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 7 and re.match(r'^[A-Z]+\d', c[0]) and c[0] != 'Id' and not set(c[0]) <= set('-'):
            ident, dossier, page, titre, compte, sorte, montre = c[:7]
            if 'retir' in sorte.lower() or 'retir' in montre.lower()[:12]:
                continue
            out.append((ident, dossier, page.replace('.html', ''), titre, compte, sorte, montre))
    return out

def carte(lot, x):
    ident, dossier, page, titre, compte, sorte, montre = x
    src = os.path.join(EC, dossier, page + '-clair-1280.webp')
    if not os.path.exists(src):
        print('image absente :', dossier, page); return ''
    cle = page
    dst = 'img/%s.webp' % cle
    shutil.copyfile(src, os.path.join(ICI, dst))
    fichiers[dst] = dst
    nouveau = sorte.lower() not in ('correction',)
    tag = '<span class="tag tag--n">Nouvel écran</span>' if nouveau else '<span class="tag">Écran corrigé</span>'
    return ('<article class="ecran" id="e-%s"><a class="ecran__img" href="%s" target="_blank" rel="noopener">'
            '<img src="%s" alt="%s" loading="lazy"></a>'
            '<div class="ecran__texte">%s<h3>%s</h3><p>%s</p><p class="ecran__nom">%s · %s</p>'
            '<button type="button" class="refus" data-refus="%s" aria-pressed="false">Je refuse cet écran</button>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-e-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label>'
            '</div></article>') % (e(cle), e(dst), e(dst), e(titre), tag, e(titre), e(montre), e(page), e(compte), e(cle), e(cle), e(cle)), nouveau

QUESTIONS = [{
  'id': 'QW20-1',
  'titre': 'Quel menu « ⋯ » sur la fiche d’un client professionnel (une société) ?',
  'contexte': ('Sur la fiche d’un particulier, le menu « ⋯ » propose « Données personnelles », qui mène à l’anonymisation. Une société cliente '
               'ne s’anonymise pas : seul le nom de sa personne de contact est une donnée personnelle, et il s’efface de lui-même trois ans '
               'après le dernier document. Aucun menu n’était dessiné pour elle.'),
  'opts': [
   {'l': 'a', 'texte': 'Trois gestes : « Noter une demande » (pour la personne de contact), « Limiter l’utilisation » et « Archiver » ; '
                       'jamais « Données personnelles » ni l’anonymisation.'},
   {'l': 'b', 'texte': 'Le même menu que pour un particulier, « Données personnelles » compris, la fenêtre disant que l’anonymisation '
                       'ne vaut pas pour une société.'},
   {'l': 'c', 'texte': 'Seulement « Archiver » : les demandes de la personne de contact se notent depuis « Données personnelles » de '
                       'l’espace de la société.'}]}]

def question(q):
    boutons = ''.join(
        '<button type="button" class="opt" data-q="%s" data-l="%s" aria-pressed="false"><span class="lettre">%s</span>'
        '<span class="otexte">%s%s</span></button>' % (
            e(q['id']), o['l'], o['l'],
            '<span class="badge">Recommandée, appliquée sans réponse</span>' if o['l'] == 'a' else '', e(o['texte']))
        for o in q['opts'])
    return ('<article class="q" id="q-%s"><header class="q__tete"><span class="q__id">%s</span><h3>%s</h3>'
            '<span class="q__etat" data-etat="%s"></span></header><div class="q__corps"><p>%s</p></div>'
            '<div class="opts" role="group" aria-label="Options de %s">%s</div>'
            '<label class="rq"><span>Remarque (facultative)</span><textarea id="rq-%s" data-rq="%s" rows="2" placeholder="Ce que vous voulez changer"></textarea></label></article>') % (
        e(q['id']), e(q['id']), e(q['titre']), e(q['id']), e(q['contexte']), e(q['id']), boutons, e(q['id']), e(q['id']))

REPONSE = ('  <section aria-labelledby="t-rep">\n    <h2 id="t-rep">Votre remarque sur QW19-3 (compte de la TVA du guichet unique)</h2>\n'
           '    <p class="chapo">Vous voulez le meilleur pour les cabinets et me laissez choisir : c’est l’option c, un compte par pays, '
           'sans aucun travail pour personne. Les « 27 comptes » ne se créent pas un par un : PILIQI crée de lui-même le compte d’un pays '
           'à la première vente vers ce pays (44575276 pour l’Allemagne, 44575056 pour la Belgique : 44575 suivi du code officiel du pays). '
           'Une société qui ne vend qu’en Belgique et en Allemagne n’a donc que ces deux comptes. Son cabinet lit d’un coup d’œil la TVA '
           'due à chaque pays, comme dans la déclaration. Quand la société ne paie qu’une partie, PILIQI répartit la somme entre les pays '
           'au prorata de la TVA de chacun, comme le fait l’administration (règlement (UE) n° 904/2010, art. 46). C’est écrit dans les règles.</p>\n  </section>\n\n')

secs, nb, nn = [], 0, 0
for lot in LOTS:
    ls = lignes(lot)
    if not ls:
        continue
    cartes = [carte(lot, x) for x in ls]
    cartes = [c for c in cartes if c]
    nb += len(cartes); nn += sum(1 for c in cartes if c[1])
    secs.append('  <section class="sec-%s" aria-labelledby="t-%s">\n    <h2 id="t-%s">W20%s · %s</h2>\n    <p class="chapo">%d écrans.</p>\n    <div class="ecrans">%s</div>\n  </section>\n\n'
                % (lot, lot, lot, lot, e(TITRES[lot]), len(cartes), ''.join(c[0] for c in cartes)))
plan = {'ecrans': [k[4:-5] for k in fichiers], 'questions': [{'id': q['id']} for q in QUESTIONS]}
g = open(os.path.join(ICI, 'gabarit.html'), encoding='utf-8').read()
H1 = 'Lot W20 : %d écrans qui manquaient à la maquette cliquable, tous acceptés sauf refus' % nb
INTRO = ('Chaque bouton de la maquette cliquable qui menait à « Cet écran n’est pas encore dessiné » mène maintenant à un écran : '
         'les fenêtres, les pages d’après un geste, les menus vus par chaque compte et les aperçus qui manquaient. Ils sont rangés '
         'par sujet ci-dessous et se voient aussi en cliquant dans la maquette. Refusez seulement ceux qui ne vous conviennent pas.')
out = (g.replace('@@SECTIONS@@', ''.join(secs)).replace('@@REPONSE@@', REPONSE)
        .replace('@@QUESTIONS@@', ''.join(question(q) for q in QUESTIONS))
        .replace('@@NNOUV@@', str(nn)).replace('@@NECR@@', str(nb))
        .replace('@@H1@@', e(H1)).replace('@@INTRO@@', e(INTRO)).replace('@@NQ@@', str(len(QUESTIONS)))
        .replace('@@PLAN@@', json.dumps(plan, ensure_ascii=False).replace('<', '\\u003c')))
assert '@@' not in out
open(os.path.join(ICI, 'ecrans-w20.html'), 'w', encoding='utf-8').write(out)
json.dump(sorted(fichiers), open(os.path.join(ICI, 'fichiers.json'), 'w'), ensure_ascii=False, indent=0)
print(nb, 'écrans', nn, 'nouveaux', len(fichiers), 'images')

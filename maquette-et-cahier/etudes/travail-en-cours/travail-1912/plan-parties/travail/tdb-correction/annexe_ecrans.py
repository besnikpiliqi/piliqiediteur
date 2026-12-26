import json, re
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
A = f'{P}/travail/avant-correction/etablissement/tableau-de-bord'
old = open(f'{A}/tableau-de-bord.ecrans.md', encoding='utf-8').read()
gestes = open(f'{P}/travail/tdb-correction/gestes-avant.md', encoding='utf-8').read()
main = open(f'{P}/sortie/etablissement/tableau-de-bord.md', encoding='utf-8').read()
entete = main.split('\n---\n', 1)[0] + '\n---\n'

def rep(t, a, b, n=1):
    assert t.count(a) == n, (a[:80], t.count(a))
    return t.replace(a, b)

# --- catalogue des gestes, repris de l'ancien fichier principal, corrigé ---
g = gestes
g = rep(g, "### Gestes : chaque bouton\n\nLes 552 boutons du relevé et les 373 gestes dessinés hors du relevé sont nommés écran par écran dans `tableau-de-bord.ecrans.md`, sous le code de leur geste. Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Aucun geste de cette partie ne porte de jeton unique sauf W2 : la liste de `demandes-repetees.md` ne nomme ni une navigation ni une préférence.",
        "## Catalogue des gestes\n\nChaque geste : ce qu'il fait, son droit (rôle par rôle : `tableau-de-bord.md`, section 5, « Geste × rôle »), ce qu'il écrit, son jeton et sa ligne au journal d'audit ; les nombres sont ceux des boutons du relevé, puis des gestes dessinés hors du relevé. Un bouton ne se montre que si le serveur accepterait son geste (`ecrans.md`, « Un bouton suit la garde de son geste »). Aucun geste de cette partie ne porte de jeton unique sauf W2 : la liste de `demandes-repetees.md` ne nomme ni une navigation ni une préférence.")
g = rep(g, "sans serveur ni export (`tableau-de-bord.md:79`, `:87`, `:89`) ; la cible N9.8 de la maquette ne se code pas |",
        "sans serveur ni export (`tableau-de-bord.md:79`, `:87`, `:89`) ; la cible d'E23.9, N9.8 « Chiffres détaillés d'un graphique » (`images-module-24/`, societe/tableau-de-bord), ne se code pas |")
g = rep(g, "| anonymiser : propriétaire ou responsable de l'établissement (`catalogue.md:33`) |",
        "| anonymiser : propriétaire ou responsable de l'établissement (`catalogue.md:33`), jamais un administrateur (point ouvert 20) |")
g = rep(g, "| N12a à N12n | « Voir », « Voir les retenues », « Ouvrir la demande » 118 + 17 | la fiche quand il n'y a qu'un document, sinon la liste filtrée exacte (`tableau-de-bord.md:19`) : a factures (E6.2), b devis (E7.1), c factures d'achat (E5.4, onglet « Reçues »), d produits et stock (E5.1, E19.1),",
        "| N12a à N12n | « Voir », « Voir les retenues », « Ouvrir la demande » 120 + 17 | la fiche quand il n'y a qu'un document, sinon la liste filtrée exacte (`tableau-de-bord.md:19`) : a factures (E6.2 : en retard, brouillons, facture rejetée ; honoraires d'un cabinet), b devis (E7.1), c factures d'achat (E5.4, onglet « Reçues »), d produits et stock (E5.1 filtrée « stock bas », E19.1 ; fiches de stock en brouillon et don sans attestation : liste des fiches d'etablissement/produits filtrée),")
g = rep(g, "remboursement à noter (paiement-en-ligne), compte à reconnecter (point ouvert 19) |",
        "remboursement à noter (paiement-en-ligne) ; « Reconnecter » ne se code pas dans le panneau (point ouvert 19) |")
g = rep(g, "| N14 | « Les caisses », « Nouveau devis », « Voir » en « hors » 4 | dans l'établissement d'un cabinet : jamais montrés (`cabinets.md:99`) |",
        "| N14 | « Les caisses », « Nouveau devis » de N26.1 2 | dans l'établissement d'un cabinet : jamais montrés (`cabinets.md:99`, `:100`) ; le « Voir » de N26.1 est N12a, celui d'E19.5 N12d |")
g = g.rstrip('\n') + '\n'

# --- dossier de chaque écran ---
d = json.load(open(f'{P}/donnees/parties/etablissement/tableau-de-bord.ecrans.json', encoding='utf-8'))
dossier = {}
for e in d['ecrans']:
    ds = {p['chemin'].rsplit('/', 1)[0] for p in e['pages']}
    assert len(ds) == 1, e['code']
    dossier[e['code']] = ds.pop()

t = old
t = rep(t, "# Tableau de bord de l'établissement · écrans et boutons\n\nAnnexe de `tableau-de-bord.md`, section 3, qui décrit chaque geste (A, L, W, N, X) : ce qu'il fait, le droit, ce qu'il écrit, son jeton et sa ligne au journal d'audit. Ici, chaque bouton du relevé (`donnees/parties/etablissement/tableau-de-bord.ecrans.json`) est nommé sous le code de son geste, avec son nombre.",
        entete + "# Tableau de bord de l'établissement · écrans et boutons\n\nAnnexe de `tableau-de-bord.md`, section 3 : le catalogue des gestes (A, L, W, N, X), puis chaque bouton du relevé (`donnees/parties/etablissement/tableau-de-bord.ecrans.json`) sous le code de son geste, avec son nombre. Chaque page est `<dossier>/<page>.html`, le dossier donné à chaque écran, avec ses images `<page>-clair-1280.webp`, `-sombre-1280`, `-clair-390` et `-sombre-390` à côté (les 41 pages et leurs 164 images vérifiées).")
t = rep(t, "- Les gestes des graphiques que la règle demande sans dessin (A8) n'ont pas de page : section 3 du fichier principal.\n",
        "- Les gestes des graphiques que la règle demande sans dessin (A8) n'ont pas de page : catalogue ci-dessous.\n\n" + g)

def pages(m):
    code = cur[0]
    return f"- Pages ({m.group(1)}), `{dossier[code]}/` : "
out = []
cur = [None]
for ligne in t.split('\n'):
    h = re.match(r'### (\S+) · ', ligne)
    if h and h.group(1) in dossier:
        cur[0] = h.group(1)
    if ligne.startswith('- Pages ('):
        ligne = re.sub(r'^- Pages \((\d+)\) : ', pages, ligne)
    out.append(ligne)
t = '\n'.join(out)

# --- E19.5, N26.1 (R04) ---
t = rep(t, "- N12d (1) : Voir → E19.1.\n- N12e (1) : Voir → E6.10.\n- N12f (1) : Voir → E6.6.\n- N13 (1) : Compter → N19.2.\n- N14 (1) : Voir.\n",
        "- N12d (2) : Voir → E19.1 · Voir (dessiné non relié sur `E19.5-a-faire` : fiche de comptage et fiche de casse en brouillon, don sans attestation ; les autres entrées de cette page sont celles des N12a, N12b, N12c, N12e, N12f déjà rangés).\n- N12e (1) : Voir → E6.10.\n- N12f (1) : Voir → E6.6.\n- N13 (1) : Compter → N19.2.\n")
t = rep(t, "- N14 (3) : Les caisses · Nouveau devis · Voir.\n",
        "- N12a (1) : Voir (dessiné non relié : facture d'honoraires en retard, brouillon de facture ; le même « Voir » mène l'avoir non utilisé à N12e).\n- N14 (2) : Les caisses · Nouveau devis.\n")
# --- E22.9 (R23, point 20) ---
t = rep(t, "- L1 (1) : Ouvrir la fiche.\n- N1 (1) : Déconnexion.\n- N12e (1) : Voir → N26.20.",
        "- L1 (1) : Ouvrir la fiche (refusé à l'administrateur : point ouvert 20).\n- N1 (1) : Déconnexion.\n- N12e (1) : Voir → N26.20.")
t = rep(t, "Ouvrir la demande ×1 (N12n) ·", "Ouvrir la demande ×1 (N12n, au responsable seul : point ouvert 20) ·")
# --- E23.9 (R20, R22) ---
t = rep(t, "États : entrées du paiement par lien (compte à reconnecter : propriétaire seul).",
        "États : entrées du paiement par lien (compte à reconnecter : à l'« À faire » de l'espace de la société, point ouvert 19).")
t = rep(t, "- A4 (1) : Voir les chiffres (maquette : N9.8).",
        "- A4 (1) : Voir les chiffres (maquette : N9.8 « Chiffres détaillés d'un graphique », `images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html` ; point ouvert 3).")
t = rep(t, "Reconnecter ×1 (N13)", "Reconnecter ×1 (N13, ne se code pas : point ouvert 19)")
# --- C21b.1, E11.1, N9.8 (R07, R23) ---
t = rep(t, "États : « À faire » : demande notée d’une personne, fiches à anonymiser.",
        "États : « À faire » : demande notée d’une personne, fiches à anonymiser (carte « À anonymiser » avant le règlement de la facture : point ouvert 26).")
t = rep(t, "États : complet ; sans « Je vends moi-même ici » ; carte d’un graphique.",
        "États : complet ; sans « Je vends moi-même ici » (« Émettre », « Facturer » de cette page : point ouvert 21) ; carte d’un graphique.")
t = rep(t, "États : propriétaire qui ne vend pas : pas de « Caisse ».",
        "États : propriétaire qui ne vend pas : pas de « Caisse » (« Nouvelle facture » dessinée : point ouvert 21).")
open(f'{P}/sortie/etablissement/tableau-de-bord.ecrans.md', 'w', encoding='utf-8').write(t)
print(len(t))

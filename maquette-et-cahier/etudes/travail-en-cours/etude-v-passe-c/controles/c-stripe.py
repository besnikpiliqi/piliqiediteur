"""Contrôle (venu de l'étude V, branché dans controles/ le 15/12/2026) « Stripe » (étude V) : depuis l'accord de l'éditeur du 15/12/2026, le prestataire de paiement en ligne se nomme
Stripe ; aucun texte d'écran, de titre, de description, d'étiquette lue (aria-label, title, alt, placeholder, valeur d'un champ)
ni de galerie ne le désigne encore sous un autre nom (« le prestataire », « prestataire de paiement », « PSP »).

Usage : python3 -I c-stripe.py [--commit <sha>] [--sortie resultats/<nom>/stripe.json]

Pages lues : pages suivies, copies identiques (leur titre et leur description leur sont propres) et galeries (index.html) ;
jamais une page d'origine d'une page à part (la maquette unique ne change pas, ecrans.md l. 17), ni une version remplacée.
Erreur : chaque emploi de « prestataire », « PSP », « plateforme de paiement », « fournisseur de paiement » qui n'a pas un des
autres sens ci-dessous ; un nom de fichier (« …-versement-du-prestataire-attente ») n'est pas lu.
Autres sens, gardés (notés à part, avec leur raison) :
 - paie : « prestataire de paie », « journal de paie du prestataire », « prestataire de la société » (missions-du-cabinet.md
   l. 16 : la paie se fait dans le logiciel du cabinet, de l'expert-comptable ou du prestataire de la société) ;
 - TVA des services : « prestataire établi hors de France », « de l'Union », « irlandais » (prestataire d'un achat) ;
 - envoi des e-mails : « prestataire d'e-mail », « d'envoi des e-mails », « [nom du prestataire] » (sous-traitant) ;
 - abonnement de PILIQI : « Prestataire d'encaissement (fictif) » et les pages de la partie 24 (N24.3, N24.4, N24.9) et leurs
   cartes : prestataire qui encaisse l'abonnement de PILIQI, pas Stripe, tant que Q24.4 attend l'éditeur ;
 - abonnement de PILIQI : toute la galerie de la partie 24 (images-module-24/index.html), dont les cartes N24.9 « Retour du
   prestataire : … » ;
 - vente : « le prestataire porte (lui-même) la mention » (C8.2 et sa carte : l'établissement qui fait les travaux d'urgence) ;
 - intitulé de compte : « 627800 Commissions et frais du prestataire de paiement » (R23.2 et sa copie) est l'intitulé d'un compte
   du plan standard du cabinet, que son propriétaire règle (production-comptable-du-cabinet.md l. 18), un compte de frais de
   tout prestataire de paiement, pas un nom donné à Stripe.
Règle : integrations-et-paiement-en-ligne.md l. 17 (« partout où ce fichier dit « le prestataire », c'est Stripe ») et l. 28
(« Les écrans nomment le prestataire partout où l'argent est en jeu »).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commun as c
import outils_v as o

SRC = 'integrations-et-paiement-en-ligne.md l. 17 (Stripe accepté : « le prestataire », c’est Stripe) et l. 28 (les écrans nomment le prestataire)'
MOT = re.compile(r'(?<![-\w])(prestataires?|PSP|plateformes? de paiement|fournisseurs? de paiement)(?![-\w])', re.I)
AUTRES = [
    ('paie', re.compile(r'prestataires? de paie\b|journal de paie du prestataire|prestataire de la société|paie[^.]{0,60}prestataire', re.I)),
    ('TVA des services', re.compile(r'prestataires? (établis? hors de France|établis?|de l.Union|irlandais|hors de France)', re.I)),
    ('envoi des e-mails', re.compile(r'prestataires? d.e-mails?|prestataire d.envoi|\[nom du prestataire\]|sous-traitant', re.I)),
    ('abonnement de PILIQI (Q24.4)', re.compile(r'prestataire d.encaissement', re.I)),
    ('vente (travaux d’urgence)', re.compile(r'le prestataire porte (lui-même )?la mention|Mention du prestataire', re.I)),
    ('intitulé d’un compte du plan standard du cabinet', re.compile(r'627800 Commissions et frais du prestataire de paiement', re.I)),
]
PAGES_ABONNEMENT = re.compile(r'(^|/)(N24\.(3|4|9)-|images-module-1d/images-module-24-N24\.(3|4|9)-)|^images-module-24/index\.html$')


def textes(p):
    """(où, texte) de la page : écran (bande ôtée), titre, description, étiquettes lues."""
    t = o.sans_bande(o.brut(p))
    out = []
    for m in re.finditer(r'<title>(.*?)</title>', t, re.S):
        out.append(('<title>', c.ns(html.unescape(m.group(1)))))
    for m in re.finditer(r'<meta\b[^>]*>', t):
        if re.search(r'name="description"', m.group(0)):
            d = re.search(r'content="([^"]*)"', m.group(0))
            if d:
                out.append(('description', c.ns(html.unescape(d.group(1)))))
    corps = re.sub(r'<(script|style|svg|title)\b.*?</\1>', ' ', t, flags=re.S)
    for m in re.finditer(r'\b(title|aria-label|alt|placeholder|value|data-tip)="([^"]*)"', corps):
        out.append((m.group(1), c.ns(html.unescape(m.group(2)))))
    ecr = re.sub(r'<[^>]+>', ' ', corps)
    out.append(('écran', c.ns(html.unescape(ecr))))
    return out


def carte_abonnement(texte, debut):
    """Dans une galerie, l'emploi est-il dans une carte d'une page de la partie 24 (N24.3, N24.4, N24.9) ?"""
    avant = texte[max(0, debut - 400):debut]
    noms = re.findall(r'N\d+\.\d+[a-z]?', avant)
    return bool(noms) and re.match(r'N24\.(3|4|9)$', noms[-1]) is not None


def main():
    commit, S, V, reg = c.charger()
    err, notes, gardes = [], [], []
    pages = o.pages_textes()
    for p in pages:
        for ou, tx in textes(p):
            for m in MOT.finditer(tx):
                fen = tx[max(0, m.start() - 80):m.end() + 80]
                raison = next((r for r, rx in AUTRES if rx.search(fen)), None)
                if raison is None and PAGES_ABONNEMENT.search(p):
                    raison = 'abonnement de PILIQI (Q24.4)'
                if raison is None and p.endswith('index.html') and carte_abonnement(tx, m.start()):
                    raison = 'abonnement de PILIQI (Q24.4), carte d’une page de la partie 24'
                ext = tx[max(0, m.start() - 70):m.end() + 70]
                if raison:
                    gardes.append({'page': p, 'ou': ou, 'texte': ext, 'raison': raison})
                    continue
                err.append(c.erreur(p, '%s : « …%s… »' % (ou, ext), 'Stripe (ou un texte qui ne nomme pas le prestataire autrement)', SRC,
                                    genre='Stripe sous un autre nom', ou=ou, mot=m.group(0)))
    notes.append('%d pages lues (suivies, copies identiques, galeries)' % len(pages))
    notes.append('%d emplois gardés dans un autre sens : %s' % (len(gardes), ', '.join(sorted({g['raison'] for g in gardes}))))
    res = c.finir('stripe', err, notes, commit)
    for i, a in enumerate(sys.argv):
        if a == '--sortie' and i + 1 < len(sys.argv):
            c.ecrire_json(sys.argv[i + 1].replace('.json', '-autres-sens.json'), gardes)
    return res


if __name__ == '__main__':
    main()

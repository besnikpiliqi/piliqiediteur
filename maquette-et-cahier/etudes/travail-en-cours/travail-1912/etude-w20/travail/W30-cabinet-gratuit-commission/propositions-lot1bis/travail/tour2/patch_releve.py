"""Met releve-lignes.md et releve-complement.tsv à jour pour le tour 2 (défauts 3 et 8)."""
import json
import os
import sys

base = sys.argv[1]
depot = sys.argv[2]
p = os.path.join(base, 'releve-lignes.md')
s = open(p, encoding='utf-8').read()


def un(vieux, neuf):
    global s
    assert s.count(vieux) == 1, (vieux[:90], s.count(vieux))
    s = s.replace(vieux, neuf)


un("# W30 · lot 1 bis · relevé des lignes des règles que touche la décision\n",
   "# W30 · lot 1 bis · relevé des lignes des règles que touche la décision\n\n"
   "**État au tour 2.** Ce relevé a été fait sous la première forme de la décision (0,22 € TTC aux seuls établissements à 8,5 %, "
   "0,20 € HT ailleurs, soit 0,24 € TTC en métropole et en Corse, question nouvelle numérotée QW30-14). Ses verdicts ligne par ligne "
   "restent pour la couverture, mais l'en-tête ci-dessous, le complément « 0,22 € TTC partout » de la fin et `releve-complement.tsv` "
   "disent l'état actuel ; le texte nouveau de chaque ligne est dans `proposition.json`. Les questions sont QW30-6 bis et QW30-7 bis "
   "(`questions-lot1bis.md`), jamais QW30-14.\n")

un("- Décision de l'éditeur : en Guadeloupe, en Martinique et à La Réunion, la commission est de 0,22 € TTC par paiement réussi par un lien, tout compris, et il n'y a rien à rendre ; métropole et Corse : 0,20 € HT, soit 0,24 € TTC ; Guyane et Mayotte : 0,20 € sans TVA.\n",
   "- Décision de l'éditeur : la commission est de 0,22 € TTC par paiement réussi par un lien, partout (métropole, Corse, Guadeloupe, Martinique, La Réunion, Guyane, Mayotte, Saint-Martin, Saint-Barthélemy, Saint-Pierre-et-Miquelon), cabinet compris, TVA comprise ; rien n'est jamais rendu ; Stripe retient 0,22 € partout ; le HT se tire des 0,22 € au taux du territoire de l'établissement du paiement ; « 0,20 € HT » disparaît des règles, hors les factures en plus d'`abonnements-formules.md` l. 33 ; le montant ne s'écrit que dans `commission-paiement-en-ligne.md`. (Au relevé : 0,22 € TTC aux seuls établissements à 8,5 %, 0,20 € HT ailleurs, soit 0,24 € TTC : remplacé.)\n")

un("- Décision de Claude, option recommandée, en sept points : 1. la retenue de Stripe ne change pas ; 2. la facture du mois tire, taux par taux, le HT B et la TVA de ce que Stripe a retenu (B + arrondi(B × taux) = total retenu) ; 3. un total sans B exact se facture un centime au-dessus avec un montant de l'arrondi (BT-114) de −0,01 €, à vérifier par la recherche, jamais par un remboursement ; 4. hausse légale du taux : même calcul, plus de remise ; 5. tout le mécanisme du trop retenu disparaît, P4 et la détection d'un remboursement fait à la main chez Stripe restent, sa suite posée en question ; 6. annonce à 0,22 € TTC à 8,5 % ; 7. forme des lignes tranchée par la recherche.\n",
   "- Décision de Claude, option recommandée : 1. le prix est une somme TTC datée de `tarifs_abonnement` ou du forfait propre, figée au passage ; 2. la facture du mois se tire, taux par taux, de ce que Stripe a retenu : TVA contenue dans la somme retenue, HT = somme − TVA, le HT exact quand il existe ; 3. sans HT exact, l'éditeur prend le centime, jamais un remboursement ni un montant de l'arrondi (la piste du BT-114 de −0,01 € est écartée par la recherche) ; 4. une hausse légale du taux se calcule de même ; 5. tout le mécanisme du trop retenu disparaît, P4 et la détection d'un remboursement fait à la main chez Stripe restent, son avoir posé en QW30-7 bis ; 6. annonce « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » ; 7. lignes conformes à l'article 242 nonies A de l'annexe II du CGI et aux règles de calcul de la facture électronique, l'écart d'une ligne à quantité × prix unitaire et la TVA des avoirs soumis au contrôle d'avant le code (W30-3, QW30-6 bis, QW30-7 bis) ; 8. écritures de la société selon ce calcul, la commission remboursée attendant son avoir en `4711` (tour 2) ; 9. le montant écrit dans le seul fichier de la commission.\n")

un("« dépend » : la ligne reste juste ou change selon la recherche (points 3 et 7) ou la question nouvelle QW30-14 (point 5).",
   "« dépend » : la ligne reste juste ou change selon la recherche (points 3 et 7) ou la question nouvelle alors numérotée QW30-14 (point 5), devenue QW30-7 bis.")

un("## Tailles des fichiers touchés (`LC_ALL=C.UTF-8 wc -m`, limite 40 000)\n",
   "## Tailles des fichiers touchés (`LC_ALL=C.UTF-8 wc -m`, limite 40 000)\n\n"
   "Tailles avant la proposition, dans la copie lue. Les tailles après sont à la fin du complément « 0,22 € TTC partout ».\n")

un("- **l. 37** · « - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propos… » : La commission attend sa facture en `4711`, que solde le paiement de cette facture : plus exact encore, la facture valant ce qui a été retenu.",
   "- **l. 37** · « - Paiement en ligne (voir « Intégrations et paiement en ligne ») : une opération se propos… » : La commission attend sa facture en `4711`, que solde le paiement de cette facture : plus exact encore, la facture valant ce qui a été retenu. **Tour 2 : à changer** : une commission que l'éditeur rembourse revient dans un versement et attend son avoir de PILIQI en `4711` (motif « Commission de PILIQI remboursée, avoir attendu »), que solde cet avoir.")

un("- **l. 40** · « - Compte d'attente : une opération bancaire ne va en `4711` que par « Mettre en attente »,… » : `4711` et commission du dernier mois de l'exercice : inchangés.",
   "- **l. 40** · « - Compte d'attente : une opération bancaire ne va en `4711` que par « Mettre en attente »,… » : `4711` et commission du dernier mois de l'exercice : inchangés. **Tour 2 : à changer** : la ligne ne laissait entrer en `4711`, hors « Mettre en attente », que les parts qui attendent leur facture et en sortent par son paiement ; la commission remboursée y entre à l'affectation du versement et en sort par son avoir, et, tant qu'elle y attend, compte dans le refus de la clôture (option c de QW30-7 bis : classée à la main).")

un("**Lignes à changer : 49 au lieu de 42.**",
   "**Lignes à changer : 51 au lieu de 42** (49 au premier complément, plus `comptabilite-cloture-banque-et-tresorerie.md` l. 37 et l. 40 au tour 2).")

un("| `lois-a-relire-suite.md` l. 20, W30-5 | dépend | à changer | L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue et la commission remboursée. |\n",
   "| `lois-a-relire-suite.md` l. 20, W30-5 | dépend | à changer | L'expert-comptable vérifie aussi le HT et la TVA tirés de la retenue et la commission remboursée. |\n"
   "| `comptabilite-cloture-banque-et-tresorerie.md` l. 37 | reste juste | à changer | Tour 2 : la part d'un versement qui rend une commission attend son avoir de PILIQI en `4711`, que solde cet avoir. |\n"
   "| `comptabilite-cloture-banque-et-tresorerie.md` l. 40 | reste juste | à changer | Tour 2 : la commission remboursée entre en `4711` à l'affectation et en sort par son avoir ; tant qu'elle y attend, elle compte dans le refus de la clôture. |\n")

# Tableau final des tailles : remplacé par les tailles réelles après application.
debut = "**Place dans les fichiers après la proposition** (`LC_ALL=C.UTF-8 wc -m`) :\n"
i = s.index(debut)
d = json.load(open(os.path.join(base, 'proposition.json'), encoding='utf-8'))
fs = sorted({e['fichier'] for e in d})
lignes = []
for f in fs:
    a = len(open(os.path.join(depot, f), encoding='utf-8').read())
    b = len(open(os.path.join(base, 'sortie', f), encoding='utf-8').read())
    c = len(open(os.path.join(base, 'sortie-avec-lot2', f), encoding='utf-8').read())
    assert b < 40000 and c < 40000, f

    def n(x):
        return f'{x:,}'.replace(',', ' ')
    lignes.append(f'| `{f}` | {n(a)} | {n(b)} | {n(c)} |')
nouveau = (debut + "\n"
           f"Tailles mesurées au tour 2 sur la copie `sortie/` (proposition seule, {len(d)} entrées, {len(fs)} fichiers) et sur "
           "`sortie-avec-lot2/` (avec `../propositions-lot2/proposition.json`), après `outils/appliquer.py` :\n\n"
           "| Fichier | Avant | Après | Après, avec le lot 2 |\n|---|---|---|---|\n" + '\n'.join(lignes) + "\n\n"
           "Chaque fichier garde son nombre de lignes avec la proposition seule ; le lot 2 ajoute ses lignes en fin de fichier. Avec le "
           "lot 2, le plus grand fichier est `cabinets.md`, du lot 2, à 39 989 caractères ; aucun fichier n'atteint 40 000.\n")
s = s[:i] + nouveau
open(p, 'w', encoding='utf-8').write(s)

t = os.path.join(base, 'releve-complement.tsv')
u = open(t, encoding='utf-8').read()
assert 'comptabilite-cloture' not in u
u = u.rstrip('\n') + '\n' + (
    ".claude/rules/comptabilite-cloture-banque-et-tresorerie.md\t37\treste juste\tà changer\tTour 2 : la part d'un versement de Stripe "
    "qui rend une commission attend son avoir de PILIQI en `4711`, motif « Commission de PILIQI remboursée, avoir attendu », que solde "
    "cet avoir (QW30-7 bis).\n"
    ".claude/rules/comptabilite-cloture-banque-et-tresorerie.md\t40\treste juste\tà changer\tTour 2 : la commission remboursée entre en "
    "`4711` à l'affectation du versement et en sort par son avoir de PILIQI ; tant qu'elle y attend, elle compte dans le refus de la "
    "clôture (QW30-7 bis ; option c : classée à la main).\n")
open(t, 'w', encoding='utf-8').write(u)

v = os.path.join(base, 'releve-lignes.tsv')
w = open(v, encoding='utf-8').read().split('\n')
n = 0
for k, ligne in enumerate(w):
    champs = ligne.split('\t')
    if len(champs) > 3 and champs[0] == '.claude/rules/comptabilite-cloture-banque-et-tresorerie.md' and champs[1] in ('37', '40'):
        champs[2] = 'à changer'
        champs[7] = champs[7] + ' Tour 2 : à changer, voir releve-complement.tsv (commission remboursée en `4711` jusqu\'à son avoir).'
        w[k] = '\t'.join(champs)
        n += 1
assert n == 2
open(v, 'w', encoding='utf-8').write('\n'.join(w))
print('ok')

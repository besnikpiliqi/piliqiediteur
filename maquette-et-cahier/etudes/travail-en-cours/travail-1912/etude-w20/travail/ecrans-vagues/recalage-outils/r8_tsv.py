"""Recalage a38cd995 : ecrans-nouveaux.tsv (textes de la commission, avoir d'une commission remboursée)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/ecrans-nouveaux.tsv'
s = open(F, encoding='utf-8').read()
P = [
    ("huit cases ; bulle du forfait avec les 0,20 € HT par paiement\t",
     "huit cases ; bulle du forfait : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » "
     "(commission-paiement-en-ligne.md l. 28, règles a38cd995)\t"),
    ("(date, établissement, facture payée, 0,20 € HT, total), lisible et téléchargeable.",
     "(date, établissement, facture payée, 0,22 € TTC retenus par Stripe, total), lisible et téléchargeable."),
    ("\tne se dessine pas : la commission est gardée en cas de remboursement ou de contestation, aucun avoir (point 4 accepté)",
     "\tne se dessine pas : la commission est gardée quand le paiement est remboursé ou contesté (commission-paiement-en-ligne.md l. 26) "
     "et rien n'est jamais rendu (l. 24) ; seul l'avoir d'une commission que l'éditeur rembourse lui-même chez Stripe se dessine "
     "(W30-PDF-AVOIR-COMMISSION, W30-AVOIR-A-DEUX ; l. 30)"),
    ("\tà dessiner, sans l'état « rendue » (la commission est gardée, point 4 accepté)",
     "\tà dessiner (W30-COMMISSIONS-LISTE, lot WBh) : colonnes de commission-paiement-en-ligne.md l. 32, sans l'état « rendue » : "
     "rien n'est jamais rendu (l. 24)"),
    ("États : aucune commission, filtre sans résultat, refus à l’opérateur simple, commission non prise par Stripe (à traiter).\t\t\tB\t"
     "écran nouveau de l'espace de l'éditeur (W30 lot 1, groupe « Espace de l’éditeur (d) »)\t\tà dessiner",
     "États : aucune commission, filtre sans résultat, refus à l’opérateur simple, commission non prise par Stripe (à traiter).\t\t\tB\t"
     "écran nouveau de l'espace de l'éditeur (W30 lot 1, groupe « Espace de l’éditeur (d) »)\t\tà dessiner (W30-COMMISSIONS-REFUS et "
     "W30-A-TRAITER, lot WBh) ; « À traiter » montre aussi le remboursement d'une commission fait chez Stripe par l'éditeur "
     "(commission-paiement-en-ligne.md l. 30)"),
    ("\tà dessiner, sans avoir pour un remboursement ou une contestation (point 4 accepté)",
     "\tà dessiner (W30-PDF-COMMISSIONS, lot WBc) : « Retenu par Stripe », HT et TVA de chaque taux tirés de la retenue, déjà payée "
     "(commission-paiement-en-ligne.md l. 24) ; un avoir seulement pour une commission que l'éditeur rembourse lui-même chez Stripe, "
     "fait par deux opérateurs (W30-AVOIR-A-DEUX, W30-PDF-AVOIR-COMMISSION ; l. 30), jamais pour un paiement remboursé ou contesté "
     "(l. 26)"),
]
for a, b in P:
    if s.count(a) != 1:
        sys.exit('introuvable : %r' % a[:80])
    s = s.replace(a, b)
nouvelles = [
    ['vague-B', 'W30-PDF-AVOIR-COMMISSION',
     "PDF de l'avoir d'une commission remboursée par l'éditeur chez Stripe (PS-7Q2F-0A27, −0,22 € TTC, déjà remboursé par Stripe)",
     "images-module-24/N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du.html, ligne de l'avoir de la commission remboursée",
     'images-module-24/N24.6-avoir-d-une-commission-remboursee.html', 'B',
     "textes de commission-paiement-en-ligne.md l. 30 et l. 38 et abonnements.md l. 50 (règles a38cd995 ; questions.md Q73)", '',
     'à dessiner (lot WBc)'],
    ['vague-B', 'W30-AVOIR-A-DEUX',
     "Avoir d'une commission remboursée, fait par deux opérateurs, choisi parmi les remboursements de la société qui n'ont pas d'avoir",
     "images-module-25/N25.16-avoir-de-piliqi.html, « Avoir d'une commission remboursée »",
     'images-module-25/N25.16-avoir-d-une-commission-remboursee.html', 'B',
     "textes de commission-paiement-en-ligne.md l. 30 et l. 38 et administration-de-l-editeur.md l. 30 (règles a38cd995 ; questions.md Q73)",
     '', 'à dessiner (lot WBh)'],
]
if 'W30-PDF-AVOIR-COMMISSION' in s.split('\n', 1)[1].split('\tW30-PDF-AVOIR-COMMISSION\t')[0] and '\tW30-PDF-AVOIR-COMMISSION\t' in s:
    sys.exit('déjà là')
s = s.rstrip('\n') + '\n' + '\n'.join('\t'.join(r) for r in nouvelles) + '\n'
open(F, 'w', encoding='utf-8').write(s)
print('ok')

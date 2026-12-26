import sys, shutil
from pathlib import Path
R = Path('/home/user/piliqiediteur/.claude/rules')
ICI = Path(__file__).resolve().parent
ED = "décision de l'éditeur du 19/12/2026"
QP = "question posée à l'éditeur"
C = "décision de Claude, option recommandée, 19/12/2026"
E = [
 ('abonnements.md',
  f"remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; {C}, S103, S136, {QP})",
  f"remboursement à l'année d'une suspension sans faute : décision de l'éditeur du 17/12/2026 ; suspension pour faute non remboursée : {ED}, S103 ; {C}, S136, {QP})"),
 ('administration-de-l-editeur.md',
  f"jour de suspension : {ED}, S103) ({C}, S103, {QP}).",
  f"jour de suspension et suspension pour faute non remboursée : {ED}, S103)."),
 ('vitesse-et-tables-de-totaux.md',
  f"compte des factures : {C}, S109, {QP})",
  f"compte des factures : {ED}, S109)"),
 ('vitesse-et-tables-de-totaux.md',
  f"({C}, S252 ; S257-Q3, S257-Q4, {QP})",
  f"({C}, S252 ; quinze mois du compte coupé : {ED}, S257-Q3 ; {C}, S257-Q4, {QP})"),
 ('integrations-et-paiement-en-ligne.md',
  f"(décision de Claude, option recommandée, 19/12/2026, S248) ({C}, S257-Q1, {QP}).",
  f"(décision de Claude, option recommandée, 19/12/2026, S248) ({ED}, S257-Q1)."),
 ('integrations-et-paiement-en-ligne.md',
  f"({C}, S257-Q1, S257-Q4, {QP})",
  f"({ED}, S257-Q1 ; {C}, S257-Q4, {QP})"),
 ('integrations-et-paiement-en-ligne.md',
  f"({C}, S257-Q3, S257-Q4, {QP})",
  f"(quinze mois du compte coupé : {ED}, S257-Q3 ; {C}, S257-Q4, {QP})"),
 ('integrations-et-paiement-en-ligne.md',
  f"(décision de Claude du 13/12/2026) ({C}, S257-Q3, {QP})",
  f"(décision de Claude du 13/12/2026) ({ED}, S257-Q3)"),
 ('api-et-webhooks.md',
  f"({C}, S257-Q1, {QP})",
  f"({ED}, S257-Q1)"),
 ('outillage.md',
  f"il n'est que client de celui de Stripe pour connecter le compte d'une société : {C}, S257-Q1, {QP})",
  f"il n'est que client de celui de Stripe pour connecter le compte d'une société : {ED}, S257-Q1)"),
 ('outillage.md',
  f"({C}, S257, S257-Q1, {QP})",
  f"({ED}, S257-Q1 ; {C}, S257, {QP})"),
 ('ecrans.md',
  f"({C}, S243, S257, S257-Q1, {QP})",
  f"({ED}, S257-Q1 ; {C}, S243, S257, {QP})"),
 ('outillage.md',
  "une heure de données perdues au plus et une reprise en quatre heures au plus, écrites sur le site public et en engagement dans les conditions générales ; une page publique de l'état du service (disponibilité, incidents), servie par PILIQI sans aucun site tiers.\n  - La page de l'état du service est servie par un serveur à part du logiciel, sans aucun site tiers, pour rester lisible quand PILIQI ne répond plus (décision de Claude du 14/12/2026).\n  - Ce serveur est une petite instance Scaleway, dans une autre zone de disponibilité de fr-par que le logiciel, sous son propre sous-domaine, qui sert une page statique ; un contrôle de cette instance appelle chaque minute une adresse de santé de PILIQI et écrit la disponibilité du jour ; les incidents s'écrivent depuis l'espace de l'éditeur, par un opérateur, et s'inscrivent au journal de l'éditeur ; la page ne porte aucune donnée d'une société (décision de Claude, option recommandée, 19/12/2026, S264, question posée à l'éditeur).\n",
  "une heure de données perdues au plus et une reprise en quatre heures au plus, écrites sur le site public et en engagement dans les conditions générales.\n  - Pas de page de l'état du service pour l'instant : ni page, ni serveur à part, ni lien « État du service » au pied du site public, ni écriture d'un incident dans l'espace de l'éditeur ; une panne se dit par l'e-mail de l'éditeur aux propriétaires et sur « Aide et contact » (décision de l'éditeur du 19/12/2026, S264 ; e-mail et « Aide et contact » : décision de Claude, option recommandée, 19/12/2026, S264).\n"),
 ('nouveau-piliqi.md',
  "compteurs des listes ; page de l'état du service, hébergement chez Scaleway et test de restauration trimestriel ;",
  "compteurs des listes ; hébergement chez Scaleway et test de restauration trimestriel (sans page de l'état du service : décision de l'éditeur du 19/12/2026, S264) ;"),
]
textes = {}
for f, a, b in E:
    t = textes.get(f) or (R / f).read_text(encoding='utf-8')
    n = t.count(a)
    if n != 1:
        sys.exit(f"ECHEC {f}: {n} fois : {a[:100]}")
    textes[f] = t.replace(a, b)
for f, t in textes.items():
    sv = ICI / (f.replace('.md', '.avant.md'))
    if not sv.exists():
        shutil.copy2(R / f, sv)
    (R / f).write_text(t, encoding='utf-8')
    print('ok', f)

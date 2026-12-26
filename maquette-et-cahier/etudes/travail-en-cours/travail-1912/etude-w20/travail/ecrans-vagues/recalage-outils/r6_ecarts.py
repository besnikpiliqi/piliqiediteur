"""Recalage a38cd995 : paragraphes de la commission dans ecarts_vague_b.py."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/ecarts_vague_b.py'
s = open(F, encoding='utf-8').read()
paires = [
    ('L.append("- **Logistique Rivage (Q37).** Forfait propre, commission à 0 € HT, avec les textes de la règle pour ce prix.")',
     'L.append("- **Logistique Rivage (Q37).** Forfait propre, commission à 0 €, avec les textes de la règle pour ce prix.")'),
    ('''L.append("- **Commissions de novembre 2027 (Q39).** Données fixes calculées au prix et aux sommes retenues de la règle "
         "(`vague-b-outils/calculs-vague-b.json`).")''',
     '''L.append("- **Commissions de novembre 2027 (Q39).** Données fixes calculées à 0,22 € TTC retenus par paiement, HT et TVA de chaque "
         "taux tirés de la retenue (`commission-paiement-en-ligne.md` l. 22 à l. 24 ; `vague-b-outils/calculs-vague-b.json`).")'''),
    ('''L.append("- **Commission à 0,22 € TTC (W30 lot 1 bis, pas encore dans les règles).** Les lots suivent le commit 348f0bf0 : 0,20 € HT, "
         "somme retenue de 0,24 € en métropole, trop retenu rendu. Quand le lot 1 bis sera commité, les textes de la commission, les cas "
         "ME-COM-NOV, MF-COM-NOV, COM-NOV-TOUTES et VERS-*, et les écrans W30-TROP-RETENU, W30-PDF-COMMISSIONS, W30-NOTE-A-DEUX et "
         "W30-A-TRAITER se reprennent sur les nouvelles règles, avant le dessin.")''',
     '''L.append("- **Commission à 0,22 € TTC (W30 lot 1 bis, commit a38cd995).** Les lots suivent les règles a38cd995 : 0,22 € TTC "
         "retenus par Stripe sur chaque paiement réussi par un lien, la même somme dans tous les territoires, rien n'est jamais rendu ; la "
         "facture du mois tire son HT et sa TVA de ce que Stripe a retenu et dit « Retenu par Stripe », déjà payée. Les écrans du trop "
         "retenu (W30-TROP-RETENU, W30-NOTE-A-DEUX) et de la remise d'une hausse du taux (W30-PDF-HAUSSE-TAUX) sont retirés ; l'avoir d'une "
         "commission remboursée par l'éditeur chez Stripe a son PDF (W30-PDF-AVOIR-COMMISSION) et son geste à deux opérateurs "
         "(W30-AVOIR-A-DEUX), et « À traiter » montre le remboursement (`commission-paiement-en-ligne.md` l. 30 et l. 38 ; questions.md "
         "Q73).")'''),
]
for a, b in paires:
    if s.count(a) != 1:
        sys.exit('introuvable : %r' % a[:80])
    s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')

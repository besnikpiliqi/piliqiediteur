"""Recalage a38cd995 : essai-porte-b/essai.py (cas de la commission repris sur les règles a38cd995)."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/essai-porte-b/essai.py'
s = open(F, encoding='utf-8').read()
BULLE = "Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe."
PEL = "Chaque paiement réussi : 0,22 € TTC retenus par Stripe pour PILIQI, en plus des frais de Stripe."
P = [
    ("x['doit_apparaitre'] = x['doit_apparaitre'] + ['Commission de PILIQI : 0,24 €']",
     "x['doit_apparaitre'] = x['doit_apparaitre'] + ['Commission de PILIQI : 0,22 €']"),
    ("""        entree_de(d, 'WBb-C8')['html_doit_contenir'] = [{'texte': 'Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus '
                                                                  'des frais de Stripe.'}]""",
     """        entree_de(d, 'WBb-C8')['html_doit_contenir'] = [{'texte': '%s'}]""" % BULLE),
    ("'citation morte au commit 348f0bf0 (« abonnements-formules.md l. 19 »,", "'citation morte au commit a38cd995 (« abonnements-formules.md l. 19 »,"),
    ("""    def retire_app(lot_nom, ident, texte):""",
     """    def ajoute_ecran(lot_nom, ident, texte):
        def f(d):
            x = ecran_de(d, lot_nom, ident)
            x['doit_apparaitre'] = x['doit_apparaitre'] + [texte]
        return f

    def ancienne_bulle(d):
        entree_de(d, 'WBa-C1')['html_doit_contenir'] = [
            {'texte': t['texte'].replace('0,22 € TTC pour PILIQI', '0,20 € HT pour PILIQI')}
            for t in entree_de(d, 'WBa-C1')['html_doit_contenir']]

    def retire_app(lot_nom, ident, texte):"""),
    ("""        ('b-remise-oubliee', retire_app('WBc', 'W30-PDF-HAUSSE-TAUX', "Remise d'une hausse du taux"), None,
         [r"WBc W30-PDF-HAUSSE-TAUX : cas ME-COM-HAUSSE, remise d.une hausse du taux, sans « Remise d'une hausse du taux »"]),""",
     """        ('b-trop-retenu', ajoute_ecran('WBc', 'W30-PDF-COMMISSIONS', 'Trop retenu à rendre : 0,00 €'), None,
         [r'WBc W30-PDF-COMMISSIONS : ancien texte de la commission à montrer \\(« Trop retenu']),
        ('b-ancienne-bulle', ancienne_bulle, None,
         [r'WBa-C1 : ancien texte de la commission à montrer \\(« 0,20 € HT pour PILIQI »\\)']),"""),
    ("""        ('a-recalcul-toutes', None, lambda c: cas_de(c, 'COM-NOV-TOUTES').update({'ttc': '19,28 €'}),
         [r'recalcul : COM-NOV-TOUTES, ttc 19,28 € dans calculs-vague-b\\.json, 19,25 € au recalcul']),
        ('a-recalcul-remise', None, lambda c: cas_de(c, 'ME-COM-HAUSSE').update({'remise_d_une_hausse_du_taux': '0,02 €'}),
         [r'recalcul : ME-COM-HAUSSE, remise 0,02 €, 0,01 € au recalcul']),""",
     """        ('a-recalcul-toutes', None, lambda c: cas_de(c, 'COM-NOV-TOUTES').update({'ttc': '18,07 €'}),
         [r'recalcul : COM-NOV-TOUTES, ttc 18,07 € dans calculs-vague-b\\.json, 18,04 € au recalcul']),
        ('a-recalcul-com-nov', None, lambda c: cas_de(c, 'ME-COM-NOV').update({'ht': '11,40 €'}),
         [r'recalcul : ME-COM-NOV, ht 11,40 € dans calculs-vague-b\\.json, 10,83 € au recalcul']),
        ('a-recalcul-avoir', None, lambda c: cas_de(c, 'ME-AVOIR-COM').update({'tva': '−0,05 €'}),
         [r'recalcul : ME-AVOIR-COM, tva −0,05 € dans calculs-vague-b\\.json, −0,04 € au recalcul']),"""),
    ("""        ('b-commission-page-societe', ajoute_app('WBa-C5', 'Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT '
                                                           'et TVA), en plus des frais de Stripe.'), None,""",
     """        ('b-commission-page-societe', ajoute_app('WBa-C5', '%s'), None,""" % PEL),
    ("""        ('b-commission-autre-page', ajoute_app('WBg-C8', 'Chaque paiement réussi : 0,24 € retenus par Stripe pour PILIQI (0,20 € HT '
                                                         'et TVA), en plus des frais de Stripe.'), None,""",
     """        ('b-commission-autre-page', ajoute_app('WBg-C8', '%s'), None,""" % PEL),
    ("""        ('b-case-ailleurs', ajoute_app('WBf-C4', "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, "
                                                 "0,20 € HT, plus la TVA du territoire de chaque établissement, en plus de ses propres frais."),""",
     """        ('b-case-ailleurs', ajoute_app('WBf-C4', "J'accepte que Stripe retienne pour PILIQI, sur chaque paiement réussi par un lien, "
                                                 "0,22 € TTC, en plus de ses propres frais."),"""),
    ("""        ('b-bulle-ailleurs', ajoute_app('WBf-C4', 'Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de '
                                                  'Stripe.'), None,""",
     """        ('b-bulle-ailleurs', ajoute_app('WBf-C4', '%s'), None,""" % BULLE),
    ("[r'recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,16 € au recalcul']",
     "[r'recalcul : VERS-7Q2F-1202, versement « frais_de_stripe » 28,60 €, 27,28 € au recalcul']"),
]
for a, b in P:
    if s.count(a) != 1:
        sys.exit('introuvable (%d) : %r' % (s.count(a), a[:90]))
    s = s.replace(a, b)
open(F, 'w', encoding='utf-8').write(s)
print('ok')

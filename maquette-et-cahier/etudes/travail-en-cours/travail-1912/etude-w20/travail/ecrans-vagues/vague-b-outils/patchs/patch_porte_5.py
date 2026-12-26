"""Tour 2 de la vague B, suite : la porte recalcule COM-NOV-TOUTES (statistiques de l'éditeur, questions.md Q64), somme des
factures des commissions de novembre 2027 de chaque société, chacune avec sa TVA (commission-paiement-en-ligne.md l. 22 et l. 23).
Lancer : python3 -I patch_porte_5.py (une seule fois)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/verif/porte-vague-b.py'
s = open(P, encoding='utf-8').read()
assert "attendu['COM-NOV-TOUTES']" not in s
a = "    attendu['MF-COM-NOV'] = recalcul_commissions(Pr, [('20', 25)])\n"
b = ("    attendu['MF-COM-NOV'] = recalcul_commissions(Pr, [('20', 25)])\n"
     "    # total de toutes les sociétés : chaque facture des commissions garde sa TVA, puis les factures s'additionnent (Q64)\n"
     "    attendu['COM-NOV-TOUTES'] = {k_: attendu['ME-COM-NOV'][k_] + attendu['MF-COM-NOV'][k_] for k_ in ('ht', 'tva', 'ttc', 'retenu')}\n")
assert s.count(a) == 1
s = s.replace(a, b)
a = "        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):\n"
b = "        if 'retenu' in v and k.startswith(('ME-COM', 'MF-COM', 'COM-')) and euros_de(v['retenu']) != c_.get('retenu_par_stripe'):\n"
assert s.count(a) == 1
s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s)
print('ok')

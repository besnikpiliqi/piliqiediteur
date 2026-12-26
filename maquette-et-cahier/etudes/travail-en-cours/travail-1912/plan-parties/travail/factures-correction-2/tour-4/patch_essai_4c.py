"""Tour 4, troisième passe : « B écrit une facture dans A » essayé deux fois : la garde de l'auteur refuse d'abord (compte
d'une autre société invisible), puis, garde ôtée dans une transaction annulée, la sécurité des lignes refuse seule."""
import sys
F = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2/tour-4/essai-factures.sql'
t = open(F, encoding='utf-8').read()
a = "SELECT essai.refus_motif($$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'X')$$, 'row-level security', 'B écrit une facture dans A');\n"
sql = "$$INSERT INTO factures (societe_id, etablissement_id, nature_document, type_client, client_id, cree_par, cree_par_nom) VALUES (1, 1, 'ticket', 'particulier', 4, 1, 'X')$$"
b = ("SELECT essai.refus_motif(" + sql + ", 'n''écrit pas dans cet établissement', 'B écrit une facture dans A : la garde de l''auteur refuse d''abord (compte d''une autre société invisible)');\n"
     "-- Les déclencheurs BEFORE passent avant la vérification de la sécurité des lignes : celle-ci s'essaie, seule, garde ôtée.\n"
     "RESET ROLE;\nBEGIN;\nALTER TABLE factures DISABLE TRIGGER factures_auteur;\nSET LOCAL ROLE piliqi_app;\n"
     "SELECT essai.refus_motif(" + sql + ", 'row-level security', 'B écrit une facture dans A : la sécurité des lignes refuse aussi, seule (garde de l''auteur ôtée)');\n"
     "ROLLBACK;\nSET ROLE piliqi_app;\n")
if t.count(a) != 1:
    sys.exit('introuvable')
t = t.replace(a, b)
open(F, 'w', encoding='utf-8').write(t)
print(len(t))

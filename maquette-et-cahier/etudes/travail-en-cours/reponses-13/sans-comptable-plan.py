"""Plan de construction : L102 à L104, L55. Passé une seule fois."""
import pathlib
P = pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad')
def fait(f, L):
    s = f.read_text(encoding='utf-8')
    for a, b in L:
        if s.count(a) != 1: print('!!', s.count(a), a[:90]); continue
        s = s.replace(a, b)
    f.write_text(s, encoding='utf-8')
fait(P / 'plan-parties/outils/tables_lots.py', [
 (' lignes_lettrage soldes_comptes_jour\n', ' lignes_lettrage soldes_comptes_jour modeles_ecriture\n'),
 ('L103 : releves_bancaires rapprochements_bancaires\n', 'L103 : releves_bancaires rapprochements_bancaires regles_affectation\n'),
 ('L55 : modeles_ecriture regles_affectation reglages_cabinet', 'L55 : reglages_cabinet')])
fait(P / 'maquette/maquette-et-cahier/cahier/5-plan-de-construction.md', [
 ('N11.5 « Balance », N11.6 « Lettrage » (étude de la partie 11, `images-module-11/`) ;', 'N11.5 « Balance », N11.6 « Lettrage » (étude de la partie 11, `images-module-11/`) ; N11.22 « Pièces », N11.23 « Modèles d’écritures » et « Depuis un modèle », N11.25 « Éditions » (`images-module-1d/`) ;'),
 ("la documentation de la comptabilité ; la même fonction que la comptabilité d'un dossier du cabinet (L53, L55), un seul code.", "la documentation de la comptabilité ; la page « Pièces » du propriétaire qui tient la comptabilité (CPT23, CPT59) ; les modèles d’écritures de la société (CPT81), dont L55 reprend la table et les gestes pour les méthodes du cabinet ; les éditions et la balance âgée (CPT82), que L58 et L59 reprennent ; la même fonction que la comptabilité d'un dossier du cabinet (L53, L55), un seul code."),
 ("deux saisies et un figement en même temps ; navigateur : chaque geste de N11.1 à N11.6.", "deux saisies et un figement en même temps, deux changements du même modèle ; modèle : montants fixes déséquilibrés refusés, brouillard équilibré, modèle désactivé absent des choix, version changée depuis l’ouverture refusée, un autre compte que le propriétaire refusé, jamais montré à l’expert-comptable ; « Pièces » : seulement ce qui attend un geste, l’écart de comptage parti dès son écriture, le classement sans motif refusé ; balance âgée : 0, 1, 30, 31, 60, 61, 90 et 91 jours de retard, totaux égaux à `411` et à `401` ; navigateur : chaque geste de N11.1 à N11.6, N11.22, N11.23 et N11.25."),
 ("(`images-module-11/` N11.7-affecter-un-remboursement).\n- **Ce que le lot écrit** : les comptes bancaires de la société ;", "(`images-module-11/` N11.7-affecter-un-remboursement) ; N11.24 « Règles d’affectation » (`images-module-1d/`).\n- **Ce que le lot écrit** : les comptes bancaires de la société ; ses règles d’affectation (CCB72), dont L57 reprend la table et les gestes pour les méthodes du cabinet et les règles d’un dossier ;"),
 ("deux affectations de la même opération en même temps ; remboursement", "deux affectations de la même opération en même temps, deux règles au même rang ; règle d’affectation : la première qui convient dans l’ordre des rangs, jamais avant un document de PILIQI, un compte auxiliaire ou de TVA déductible ou collectée refusé, une règle désactivée sans proposition, rien d’écrit sans « Valider », un autre compte que le propriétaire refusé ; remboursement"),
 ("navigateur : chaque geste de N10.5, N11.7, N10.7 et N5.10,", "navigateur : chaque geste de N10.5, N11.7, N11.24, N10.7 et N5.10,"),
 ("N11.14 « Bilan d'ouverture » (`images-module-11/`) ; N17.9", "N11.14 « Bilan d'ouverture » (`images-module-11/`) ; N11.21 « Déclaration 2035 » (`images-module-1d/`) ; N17.9"),
 ("la catégorie proposée et les comptes annuels ; la liasse ;", "la catégorie proposée et les comptes annuels ; la liasse ; la déclaration 2035 d’une société à la déclaration contrôlée (CCB62), dont L76 reprend le code pour un dossier ;"),
 ("les à-nouveaux reprennent les soldes des comptes de bilan, le résultat en `12`.", "les à-nouveaux reprennent les soldes des comptes de bilan, le résultat en `12` ; 2035 : recettes encaissées 18 500,00 € − dépenses 2 312,28 € − amortissements 833,00 € = bénéfice 15 354,72 €."),
 ("clôture et saisie en même temps ; « Sans objet »,", "clôture et saisie en même temps ; 2035 : chaque case et son compte, bénéfice et déficit, cases saisies comptées, préparée de nouveau jusqu’au dépôt noté puis refusée, refusée hors de la déclaration contrôlée et à un autre que qui tient la comptabilité, clôture refusée sans elle ; « Sans objet »,"),
 ("chaque geste de N11.8 à N11.12 et N11.14.", "chaque geste de N11.8 à N11.12, N11.14 et N11.21."),
])

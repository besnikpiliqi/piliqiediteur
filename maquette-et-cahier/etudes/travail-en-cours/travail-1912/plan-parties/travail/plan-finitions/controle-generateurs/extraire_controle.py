"""Tire de l'essai du socle (essai-socle.sql) les blocs SQL que recopient les annexes de commun/tables-de-la-base,
mot pour mot, les variables de psql (:S, :SE, :EA, :OP, :L, :E, :LA, :SC) remplacées par leur expression entière.
Écrit travail/plan-socle/extraits/<nom>.sql ; ne touche à rien d'autre."""
import os
import re

T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-socle'
SQL = open(f'{T}/essai-socle.sql', encoding='utf-8').read().split('\n')
VARS = {
    'SE': "NULLIF(current_setting('piliqi.societe_ecriture', true), '')::bigint",
    'SC': "string_to_array(NULLIF(current_setting('piliqi.societes_clientes', true), ''), ',')::bigint[]",
    'EA': "NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint",
    'OP': "NULLIF(current_setting('piliqi.operateur_id', true), '')::bigint",
    'LA': "string_to_array(NULLIF(current_setting('piliqi.liens_actifs', true), ''), ',')::bigint[]",
    'S': "NULLIF(current_setting('piliqi.societe_id', true), '')::bigint",
    'L': "string_to_array(NULLIF(current_setting('piliqi.etablissements_lisibles', true), ''), ',')::bigint[]",
    'E': "string_to_array(NULLIF(current_setting('piliqi.etablissements_ecriture', true), ''), ',')::bigint[]",
}
RX = re.compile(r'(?<![:\w]):(SE|SC|EA|OP|LA|S|L|E)\b')


def ligne(motif, depuis=0):
    for k in range(depuis, len(SQL)):
        if SQL[k].startswith(motif):
            return k
    raise SystemExit(f'introuvable : {motif}')


def fin_d_instruction(l):
    """Vrai si la ligne finit une instruction SQL (hors commentaire de fin de ligne)."""
    return l.split(' -- ', 1)[0].rstrip().endswith(';')


def bloc(debut, fin, sauf=()):
    """Recopie les lignes [debut, fin) ; retire en entier chaque instruction propre à l'essai (SELECT essai.…, ou qui
    nomme une table d'essai de `sauf`), jusqu'à la ligne qui la finit par « ; », et une ligne de commentaire qui en
    nomme une ; n'en laisse jamais une suite orpheline."""
    out, saute = [], False
    for l in SQL[debut:fin]:
        if saute:
            saute = not fin_d_instruction(l)
            continue
        if l.lstrip().startswith('--'):
            if any(s in l for s in sauf):
                continue
            out.append(RX.sub(lambda m: VARS[m.group(1)], l))
            continue
        if l.startswith('SELECT essai.') or any(s in l for s in sauf):
            saute = not fin_d_instruction(l)
            continue
        out.append(RX.sub(lambda m: VARS[m.group(1)], l))
    while out and not out[-1].strip():
        out.pop()
    return '\n'.join(out) + '\n'


os.makedirs('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/controle-generateurs/extraits', exist_ok=True)
a = ligne('-- 0000_00_00_000000')
b = ligne('-- Droits par défaut : une fonction créée après eux', a)
c = ligne('CREATE OR REPLACE FUNCTION public.jour_de_l_etablissement')
d = ligne('-- garde_auteur_de_l_etablissement', c)
e = ligne('-- verrouiller_lien_du_cabinet', d)
e2 = ligne('-- garde_auteur_avec_expert_comptable', e)
f = ligne('-- Forme d\'une fonction d\'effacement', e2)
g = ligne('-- Recherche « contient »', f)
h = ligne('\\echo \'=== 4.', g)
morceaux = {
    'premieres-migrations': bloc(a, b),
    'jour': bloc(c, d),
    'gardes-l04': bloc(d, e, sauf=('documents_essai', 'depenses_essai')),
    'lien': bloc(e, e2),
    'gardes-l50': bloc(e2, f, sauf=('depenses_essai',)),
    'effacement': bloc(f, g),
    'recherche': bloc(g, h),
}
# contrôles V01 à V14 : un bloc par contrôle
v0 = ligne("INSERT INTO essai.controles (code, libelle, requete) VALUES")
v1 = ligne("\\c essai_socle piliqi_controle", v0)
texte = '\n'.join(SQL[v0 + 1:v1])
for m in re.finditer(r"\('(V\d\d)', '((?:[^']|'')*)', \$c\$\n(.*?)\n\$c\$\)", texte, re.S):
    morceaux[m.group(1)] = m.group(2).replace("''", "'") + '\n' + m.group(3) + '\n'
for nom, t in morceaux.items():
    assert not RX.search(t), nom
    open(f'/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/plan-finitions/controle-generateurs/extraits/{nom}.sql', 'w', encoding='utf-8').write(t)
    print(nom, len(t))

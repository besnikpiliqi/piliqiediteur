import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
a = "Option (a), appliquée en attendant : ainsi (annexe 1, « Modèles »).\n"
assert t.endswith(a) or t.count(a) == 1, 'ancre'
point = ("17. Question : « instants et charges des tables techniques » : tables-de-la-base.md:78 veut des instants `timestamptz` "
         "et tables-de-la-base.md:80 des textes à longueur contrainte, alors que tables-de-la-base.md:32 et tables-de-la-base.md:44 "
         "gardent les tables de Laravel telles qu'il les écrit, en secondes depuis 1970 et en charges sérialisées de longueur libre ; "
         "un `integer` y déborde le 19 janvier 2038. Recommandation : ces secondes en `bigint` borné `>= 0`, `failed_jobs.failed_at` "
         "en `timestamptz(0)` sans heure par défaut, les charges sérialisées en `text` sans longueur maximale, chaque autre texte "
         "avec sa longueur nommée. Option (a), appliquée en attendant : ainsi (annexe 1, « Tables techniques de Laravel », essai T21).\n")
i = t.index(a) + len(a)
t = t[:i] + point + t[i:]
open(p, 'w', encoding='utf-8').write(t)
print(len(t))

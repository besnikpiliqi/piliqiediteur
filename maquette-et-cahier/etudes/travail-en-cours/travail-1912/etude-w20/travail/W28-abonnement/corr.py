p='recherche-droit-et-deontologie.md'
s=open(p,encoding='utf-8').read()
reps=[
("il doit pouvoir garder son compte et ses données s'il quitte son cabinet (analyse, liée aux articles 145, 155 et à la liberté de choix rappelée à l'article 164). C'est essentiel pour la revente (F).",
 "il doit pouvoir garder son compte et ses données s'il quitte son cabinet (analyse). L'article 164 du décret, écrit à propos de la reprise d'une clientèle, ajoute : « En toutes circonstances, ces personnes veillent à la sauvegarde de la liberté de choix des clients ou adhérents. » C'est essentiel pour la revente (F)."),
("le cabinet « ne voit rien de l'abonnement de son client » et aucune facture de PILIQI ne parle d'une autre société.",
 "le cabinet lié et l'expert-comptable déclaré « ne voient rien de l'abonnement de leur client » et « aucune facture ne parle d'une autre société »."),
("la règle « chaque société paie son abonnement ».","la règle « Chaque société paie son propre abonnement »."),
]
for a,b in reps:
    assert s.count(a)==1,a[:60]
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)

p='recherche-droit-et-deontologie.md'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a))
    s=s.replace(a,b)
rep("**Effet** : un éditeur est un tiers. Il ne peut pas payer l'expert-comptable, « à quelque titre que ce soit ».",
"""**Effet** : un éditeur est un tiers. Il ne peut pas payer l'expert-comptable, « à quelque titre que ce soit ».

**Ce que la loi PACTE (n° 2019-486) a ajouté à l'article 24** (recueil p. 32) :

> « Des honoraires complémentaires aux honoraires de diligence, liés à la réalisation d'un objectif préalablement déterminé, sont possibles mais ne doivent en aucun cas conduire à compromettre l'indépendance des membres de l'ordre ou à les placer en situation de conflit d'intérêts. Ces honoraires complémentaires peuvent s'appliquer à toutes missions à l'exception de celles mentionnées aux deux premiers alinéas de l'article 2 ou de celles participant à la détermination de l'assiette fiscale ou sociale du client. »

**Effet** (analyse) : cet ajout parle d'honoraires, donc de sommes payées par le client. Il n'efface pas l'interdiction d'une rémunération venue d'un tiers et n'autorise pas une prime versée par un éditeur.

**Article 2 (les missions)**, recueil p. 13 : réviser et apprécier les comptabilités, attester les comptes, tenir et surveiller les comptabilités, organiser et analyser. Vendre ou recommander un logiciel n'y figure pas : on passe par l'article 22 (1.2).

**Article 23 (la promotion)**, recueil p. 31 : les conditions des « actions de promotion » sont fixées par décret, c'est l'article 152 du code de déontologie (1.4).""")
rep("Mêmes sources que 1.1 (recueil p. 29-30).","Mêmes sources que 1.1 (recueil p. 28-30).")
rep("Officiel : https://www.legifrance.gouv.fr/codes/id/LEGISCTA000025599334 ; lu dans le recueil de mars 2024.",
    "Lu dans le recueil de mars 2024 (lien au § 1.1).")
rep("**Conseil régional de Bretagne** (FAQ, https://www.bretagne.experts-comptables.fr/faq/), cas d'un éditeur qui propose un partenariat :",
    "**Conseil régional de Bretagne** (FAQ, https://www.bretagne.experts-comptables.fr/faq/ ; page publiée le 11/04/2024 selon ses données techniques, donc avant la doctrine rapportée de 2026), cas d'un éditeur qui propose un partenariat :")
rep("https://bofip.impots.gouv.fr/bofip/140-PGP.html/identifiant=BOI-TVA-DECLA-30-20-20-10-20131018 )",
    "https://bofip.impots.gouv.fr/bofip/140-PGP.html , version en vigueur depuis le 18/10/2013)")
rep("(https://bofip.impots.gouv.fr/bofip/700-PGP.html/identifiant=BOI-TVA-BASE-10-20-30-20120912)",
    "(https://bofip.impots.gouv.fr/bofip/700-PGP.html , version en vigueur depuis le 12/09/2012)")
rep("10. https://bofip.impots.gouv.fr/bofip/140-PGP.html/identifiant=BOI-TVA-DECLA-30-20-20-10-20131018","10. https://bofip.impots.gouv.fr/bofip/140-PGP.html")
rep("13. https://bofip.impots.gouv.fr/bofip/700-PGP.html/identifiant=BOI-TVA-BASE-10-20-30-20120912","13. https://bofip.impots.gouv.fr/bofip/700-PGP.html")
rep("Cela prouve en même temps que le cabinet est rémunéré par un tiers.","Cela renforce l'idée que le cabinet est rémunéré par un tiers ; la qualification de TVA ne lie pas l'Ordre.")
rep("propose 20 % récurrent à vie, expert-comptable compris. Contraire aux textes ci-dessus.",
    "propose 20 % récurrent à vie, expert-comptable compris. Pour un expert-comptable inscrit à l'Ordre, cela paraît contraire à l'article 24 (analyse).")
open(p,'w',encoding='utf-8').write(s)

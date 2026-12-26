import sys,pathlib,re
CA=pathlib.Path('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/cahier'); txt={}; err=[]
def g(p):
    if p not in txt: txt[p]=p.read_text(encoding='utf-8')
def rem(p,a,b,n=1):
    g(p); c=txt[p].count(a)
    if c!=n: err.append(f'{p.name}: {c} fois « {a[:90]} »'); return
    txt[p]=txt[p].replace(a,b)
C=CA/'5-plan-de-construction.md'
rem(C," Le lot n'attend pas l'accord sur la plateforme agréée des factures de l'éditeur (Q24.5).","")
rem(C,"(répartition d'une provision, lectures de la fin du lien)","(dernière facture d'un dossier au lien terminé, lectures de la fin du lien)")
rem(C,"l'accord écrit de l'éditeur sur la plateforme agréée de ses factures (Q24.5, ouverte) : tant qu'il manque, le lot attend et l'étape 12 reste ouverte, sans retenir aucun autre lot que L84 et la suite de l'étape 13 ; le compte Stripe","le compte SUPER PDP au nom de l'entreprise PILIQI, séparé de ceux des sociétés, pour ses factures (décision de l'éditeur) ; le compte Stripe")
rem(C,"- **Marques** : « Attend l'accord de l'éditeur : plateforme agréée des factures de l'éditeur (Q24.5) ».\n","- **Marques** : aucune.\n")
rem(C,", L80 (conservation, effacements, violations) ; et de la réponse écrite de l'éditeur sur les outils extérieurs d'administration, de surveillance, de journaux ou de statistiques (Q25.7 de l'étude de la partie 25, ouverte), sans laquelle le lot ne commence pas ; l'annulation d'une cession attend en plus sa réponse sur Q25.10, ouverte, et ne s'écrit qu'après elle.",", L80 (conservation, effacements, violations).")
rem(C,"la réponse de l'éditeur sur Q25.7 (« Outillage » ; « Administration de l'éditeur ») : tant qu'elle manque, le lot attend et l'étape 13 reste ouverte, ses écrans se dessinant seulement dans la maquette, celui de l'annulation d'une cession marqué « Question ouverte » (Q25.10) ; les écrans E25.1","aucun outil extérieur d'administration ni de surveillance (OUT29) ; les écrans E25.1")
rem(C,"- **Marques** : « Attend l'accord de l'éditeur : outils extérieurs de l'espace de l'éditeur (Q25.7) ; annulation d'une cession (Q25.10) ».\n","- **Marques** : aucune.\n",2)
rem(C,"; l'annulation d'une cession après la réponse à Q25.10.","; l'annulation d'une cession (ADM99), avec ses tests : cession annulée d'un établissement ouvert, fermé temporairement et fermé pour cessation ; refus avec un document, un paiement ou un mouvement de stock postérieur, avec une sortie de stock encore en cours, avec un seul opérateur, pour une société résiliée ou révoquée ; stock et coûts retrouvés au centime ; deux annulations en même temps et annulation pendant une vente.")
rem(C," ; et de la réponse de l'éditeur sur Q25.7 comme L84 ; l'annulation d'une cession attend Q25.10, ouverte.",".")
rem(C,"(Q24.4, close : Stripe, sur le compte de l'éditeur, décision de l'éditeur ; Q24.5 de l'étude de la partie 24, ouverte)","(Stripe, sur le compte de l'éditeur ; SUPER PDP, par un compte au nom de l'entreprise PILIQI : décision de l'éditeur)")
if err: print('\n'.join(err)); sys.exit(1)
if '--ecrit' in sys.argv:
    for p,t in txt.items(): p.write_text(t,encoding='utf-8')
print('prêt')

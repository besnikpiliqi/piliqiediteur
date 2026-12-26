import sys
exec(open("/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/outils/releve_regles_w30.py").read().split("# ---------------------------------------------------------------- controles")[0])
vus={(x["f"],x["n"]) for x in E}|set(D)
for f,debut in (("integrations-et-paiement-en-ligne.md",10),("abonnements.md",13),("abonnements-formules.md",13)):
    L=open(chemin(f),encoding="utf-8").read().split("\n")
    for i,l in enumerate(L,1):
        if i>=debut and l.strip() and (f,i) not in vus:
            print("%s:%d: %s"%(f,i,l.strip()[:230]))

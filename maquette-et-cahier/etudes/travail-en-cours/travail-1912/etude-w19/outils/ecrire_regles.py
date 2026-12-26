import json, subprocess
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w19/'
RG='/home/user/piliqiediteur/.claude/rules/'
AJ=json.load(open(W+'outils/ajouts.json',encoding='utf-8'))
def wc(p):
    return subprocess.run(['wc','-m',p],capture_output=True,text=True,env={'LC_ALL':'C.UTF-8'}).stdout.split()[0]
texte=open(W+'guichet-unique-oss.md',encoding='utf-8').read()
o=[]
o.append("# Règles proposées par l'étude W19 · guichet unique OSS\n")
o.append("Trois parties : (a) le nouveau fichier de règles, en entier ; (b) les ajouts en fin de puce de fichiers existants, sans ajouter ni retirer aucune puce, puis, à part, les mots que trois contradictions demandent de remplacer ; (c) la ligne du tableau de `CLAUDE.md`.\n")
o.append("Chaque décision de droit porte « (décision de Claude, option recommandée, 20/12/2026, S291) » et les numéros suivants, jusqu'à S307 ; S290 était le dernier pris. Une décision qui répond à une question de `questions-w19.md` porte aussi son numéro (QW19-n) ; elle s'applique sans réponse, par son option a.\n")
o.append("## (a) Nouveau fichier `.claude/rules/guichet-unique-oss.md`\n")
o.append("Taille : %s caractères (`LC_ALL=C.UTF-8 wc -m`), sous 30 000. Le même texte est seul dans `etude-w19/guichet-unique-oss.md` : les numéros de ligne que citent les autres fichiers de l'étude (« guichet-unique-oss.md l. NN ») sont les siens.\n" % wc(W+'guichet-unique-oss.md'))
o.append("````markdown\n"+texte.rstrip('\n')+"\n````\n")
o.append("## (b) Ajouts en fin de puce\n")
o.append("Chaque ajout se colle à la fin exacte de la ligne citée (après son dernier caractère), sans retour à la ligne ; aucune puce ne s'ajoute ni ne se retire. Les tailles sont celles du fichier avant et après tous ses ajouts, mesurées sur des copies (`etude-w19/simulation/`, par `etude-w19/outils/ajouts.py`), toutes sous 40 000.\n")
tailles={}
for a in AJ:
    f=a['fichier']
    if f not in tailles:
        tailles[f]=(wc(RG+f),wc(W+'simulation/'+f))
vu=set()
n=0
for a in AJ:
    f=a['fichier']; n+=1
    if f not in vu:
        vu.add(f)
        o.append("### `%s` (%s → %s caractères)\n" % (f,tailles[f][0],tailles[f][1]))
    o.append("%d. Ligne %d. Fin actuelle de la puce : « …%s »\n\n   Ajout : « %s »\n" % (n,a['ligne'],a['fin'],a['ajout']))
o.append(open(W+'outils/contradictions.md',encoding='utf-8').read())
o.append("## (c) Ligne du tableau de `CLAUDE.md`\n")
o.append("À placer juste après la ligne de « Territoires (DOM, Guyane, Mayotte, … » :\n")
o.append("```\n| Guichet unique OSS : champ, inscription notée et sa fin, taux des pays de l'Union, prix, pays et trimestre d'une ligne, avoirs, déclaration trimestrielle préparée, dépôt et paiement notés, retard, registre, comptes, lectures, CA3 et e-reporting | `guichet-unique-oss.md` |\n```\n")
open(W+'regles-proposees.md','w',encoding='utf-8').write('\n'.join(o))
print(wc(W+'regles-proposees.md'))

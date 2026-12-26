import re
p='4-a-faire-verifier-par-un-professionnel.md'; t=open(p,encoding='utf-8').read()
n=0
def bloc(m):
    global n
    if re.search(r"\bAPI\b|api-et-webhooks",m[0]):
        n+=1; return ''
    return m[0]
t=re.sub(r"(?ms)^\*\*Complément \(partie 22\)\.\*\*\n.*?(?=^\*\*Complément|^#{1,3} |\Z)",bloc,t); print('compléments',n)
def r(a,z):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,z)
r("(« API », « webhooks », « Factur-X », « e-reporting »)","(« Factur-X », « e-reporting »)")
r("- Les mots « webhooks » et « e-reporting », expliqués par une bulle, sont-ils permis","- Le mot « e-reporting », expliqué par une bulle, est-il permis")
# R380
r("l'argent va du client au compte de l'établissement chez son prestataire, ouvert au nom de sa société, jamais à un compte de l'éditeur ;","l'argent va du client au compte Stripe qui sert à l'établissement, toujours au nom de sa société, jamais à un compte de l'éditeur ;")
r("ni champ de paiement, ni choix de moyen, ni case de consentement ; aucune page de PILIQI ne charge rien du prestataire.","ni champ de paiement, ni choix de moyen, ni case de consentement ; elle seule charge Stripe.js, que demandent les conditions de Stripe Connect, sans aucun champ de carte.")
r("par l'accès que l'établissement a donné à son compte,","par l'accès que la société a donné à son compte (Stripe Connect),")
r("4. L'éditeur n'a aucun compte chez le prestataire pour les établissements et ne prend rien sur les paiements.","4. L'éditeur a un compte de plateforme Stripe Connect, qui ne reçoit jamais l'argent d'un paiement : Stripe y verse la seule commission de PILIQI, retenue sur chaque paiement réussi (`commission-paiement-en-ligne.md`).")
# R383
r("les frais retenus vont à la charge du prestataire, ou en attente en `4711`.\n\n**Pourquoi**","les frais retenus vont à la charge du prestataire, ou en attente en `4711` ; la commission de PILIQI, retenue sur chaque paiement, a sa facture (`commission-paiement-en-ligne.md`).\n\n**Pourquoi**")
# R384
r("- Aucune donnée de carte ni l'IBAN du payeur ne passe par PILIQI ; aucune page de PILIQI ne charge rien du prestataire.","- Aucune donnée de carte ni l'IBAN du payeur ne passe par PILIQI ; la page publique du lien de paiement charge Stripe.js, aucune autre page de PILIQI ne charge rien du prestataire.")
r("le numéro de la facture, le montant, la devise et le nom de l'établissement ; il en reçoit","le numéro de la facture, le montant, la devise, le nom de l'établissement et la commission de PILIQI ; il en reçoit")
# R385
i=t.index('## R385 · '); j=t.index('**Pourquoi**',i); k=t.index('**Ce que PILIQI fait**',j); l=t.index('**Ce sur quoi repose',k); m=t.index('\n## ',l)
print(t[j:k]); print(t[l:m])
tete="""## R385 · Le compte Stripe de la société : qui le connecte, ce que PILIQI en garde, comment il finit ; qui crée un lien

**Question.** Qui connecte le compte Stripe et qui crée un lien, comment PILIQI s'assure que le compte est au nom de la société, que garde-t-il de ce compte, et que devient-il à la coupure, à la fermeture et à la cession ?

**Décision de Claude (option recommandée).**
- La société a un compte Stripe, à son nom et sous son contrat, dont chaque établissement se sert, sauf celui pour lequel le propriétaire en connecte un autre au nom de la même société ; le propriétaire seul le connecte, le coupe et le reconnecte dans « Intégrations », la double authentification redemandée, jamais depuis un poste reconnu ; le lien se crée et se retire par tout compte autorisé à encaisser dans l'établissement, le propriétaire compris.
- Stripe ne donne pas le SIREN : PILIQI lit le nom du titulaire, le montre, et le propriétaire confirme par une case que le compte est celui de sa société, avant tout lien.
- PILIQI ne garde aucune clé, aucun jeton ni aucun secret propre à la société : seulement l'identifiant du compte, son état, le nom lu, la confirmation et leurs dates ; coupé, le compte n'ouvre plus rien, ses contestations, remboursements et versements se lisent encore quinze mois ; la fermeture et la cession d'un établissement ferment ses liens et coupent le compte propre à cet établissement, jamais celui de la société.

"""
fait="""**Ce que PILIQI fait**

1. « Connecter votre compte Stripe » : société validée, régime de TVA choisi, commission de PILIQI acceptée ; le propriétaire va sur la page d'autorisation de Stripe puis revient ; refus : « Le compte de paiement en ligne ne se connecte pas depuis un poste reconnu. »
2. États : à confirmer, à compléter chez Stripe, connecté, à reconnecter, en erreur, coupé, débranché, abandonné ; seul un compte connecté ouvre un lien ou un passage.
3. Journal d'audit de la société : acceptation de la commission, connexion, confirmation, abandon, coupure, débranchement, reconnexion, création et retrait d'un lien ; alerte de sécurité au propriétaire à la connexion, à la coupure et au débranchement.
4. Le cabinet lié et l'expert-comptable déclaré ne connectent, ne coupent ni ne voient aucun compte, ne créent ni ne retirent aucun lien.
5. Règles : `integrations-et-paiement-en-ligne.md` ; `commission-paiement-en-ligne.md` ; `comptes-et-equipe.md` ; `connexion-et-securite.md` ; `developpement.md` (« Violation de données »).

"""
pq=t[j:k]; so=t[l:m]
open('/dev/shm/ed/r385.txt','w').write(pq+'\n=====\n'+so)
pq=re.sub(r"(?m)^- Les secrets ne sont jamais dans le code.*\n","- Un secret qui n'est pas gardé ne peut pas fuir : les clés de la plateforme sont des secrets de l'éditeur, jamais en base, dans le dépôt ni dans un journal (`developpement.md`, « Sécurité »).\n",pq)
pq=pq.replace("ne va jamais vers un compte qu'un autre que le propriétaire a branché ; le branchement est un droit de la société","ne va jamais vers un compte qu'un autre que le propriétaire a connecté ; la connexion est un droit de la société")
so=so.replace("- La comparaison du SIREN que rend le prestataire suffit-elle à établir que le compte est celui de la société ?","- Le nom lu chez Stripe et la confirmation écrite du propriétaire suffisent-ils à établir que le compte est celui de la société ?")
t=t[:i]+tete+pq+fait+so+t[m:]
t=re.sub(r"(?m)^\| R385 \|.*$",lambda x:"| R385 | Compte Stripe de la société, créateurs d'un lien | Propriétaire seul, double authentification, jamais d'un poste reconnu ; nom lu et confirmé ; aucun secret gardé ; quinze mois de lecture après la coupure ; lien par qui peut encaisser, propriétaire compris |"+'|'.join(x[0].split('|')[4:]),t)
open(p,'w',encoding='utf-8').write(t)
for x in re.finditer(r"R36[0-7]\b|\bAPI\b|moi-même|Q23\.1\b",t): print(t[:x.start()].count('\n')+1,re.sub(r'\s+',' ',t[max(0,x.start()-90):x.end()+90]))
print(re.search(r"(?m)^\| R385 \|.*$",t)[0])

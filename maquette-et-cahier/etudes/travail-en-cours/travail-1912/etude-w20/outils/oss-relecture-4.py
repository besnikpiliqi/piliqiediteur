R='/home/user/piliqiediteur/.claude/rules/'
def edit(f, old, new):
    p=R+f; t=open(p,encoding='utf-8').read()
    assert t.count(old)==1, (f, old[:70], t.count(old))
    open(p,'w',encoding='utf-8').write(t.replace(old,new))
G='guichet-unique-oss.md'
edit(G,"une note de dépôt déjà écrite ne se remplace que par une note du même total déclaré, sinon PILIQI extourne l'écriture du dépôt par une extourne liée et la refait d'après la nouvelle note, au brouillard quand le total déclaré diffère du préparé",
 "une note de dépôt déjà écrite qui change la date ou le total déclaré fait supprimer par PILIQI le brouillard de l'écriture du dépôt, ou extourner cette écriture validée par une extourne liée, ses lettrages délettrés, puis la refaire d'après la nouvelle note, comme le dit « Comptes » ; quand le total déclaré change, les affectations des paiements de la déclaration se défont d'abord (voir « Comptabilité de la société : clôture, banque et trésorerie », « Banque »)")
edit(G,"l'écriture du dépôt se génère d'après la déclaration préparée, et l'écart entre les deux totaux",
 "l'écriture du dépôt se génère d'après la déclaration préparée quand elle a un écart ou un pays négatif, et l'écart entre les deux totaux")
edit('comptabilite.md',"qui a un écart, un pays négatif ou un total déclaré différent du préparé",
 "qui a un écart, un pays négatif ou, hors « Tenue hors de PILIQI », un total déclaré différent du préparé")
edit('comptabilite-cloture-banque-et-tresorerie.md',"ses lettrages se délettrent, et l'opération revient à affecter",
 "ses lettrages se délettrent, ce qu'elle avait baissé ou confirmé (restant à payer d'un achat, paiement noté, remboursement à rapprocher) revient à son état d'avant, et l'opération revient à affecter")

import re
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/plan/'
def ligne(pid,nom):
    for l in open(P+pid+'.md',encoding='utf-8').read().split('\n'):
        c=re.split(r'(?<!\\)\|',l)
        if len(c)==7 and c[1].strip()==nom: return c
    raise SystemExit(('absente',pid,nom))
R={}
def r(pid,b,e,q,t,g): R.setdefault(pid,[]).append((b,e,q,t,g))
def comme(pid,b,e,q,de,nom):
    c=ligne(de,nom); r(pid,b,e,q,c[4].strip(),c[5].strip())
S={'cabinet/conseil-et-is':['Noter le dépôt','Préparer une nouvelle estimation'],'cabinet/ecritures':['Saisir la correction'],'cabinet/identification-du-client':['Préparer le bilan d’ouverture'],'cabinet/inviter-le-client':['Composer l’équipe'],'cabinet/juridique':['Saisir l’écriture'],'cabinet/membres-et-equipes':['Déclarer la qualité'],'cabinet/recettes-et-depenses':['Importer un relevé']}
r('cabinet/conseil-et-is','Remettre au client','N17.3, N18.1, R18.1','Remet au client l’estimation, qu’il lit sous « Impôts et taxes », ou le livrable, copié dans sa société.','`estimations_is`, `documents_remis`','missions-du-cabinet.md:43, production-comptable-du-cabinet.md:37')
comme('cabinet/echanges','Refuser','N16.10','Refuse la demande de lien : aucun lien ni dossier ne naît.','cabinet/echanges','Refuser la demande')
comme('cabinet/honoraires-a-facturer','Émettre la facture','N17.5','Émet la facture d’une ligne prête, avec son jeton.','cabinet/honoraires-a-facturer','Émettre les 5 factures prêtes')
comme('cabinet/identification-du-client','Refuser','N26.22','Refuse la demande de lien : aucun lien ni dossier ne naît.','cabinet/echanges','Refuser la demande')
r('cabinet/mission','Envoyer la réponse','N15.2','La société répond à la demande du cabinet, par un texte ou des fichiers.','`messages`, `demandes_documents`, `questions_dossier`, `pieces_deposees`, `fichiers_en_controle_societe`, `place_documents`','echanges-cabinet-client.md:17, echanges-cabinet-client.md:26')
comme('cabinet/mission','Je n’ai pas ce document','N15.2','La société répond qu’elle n’a pas le document, avec un mot obligatoire.','cabinet/echanges','Je n’ai pas ce document')
comme('cabinet/paie-et-dsn','Envoyer les variables de décembre','E18.1, N18.1','La société envoie les variables de paie du mois par un échange « Paie ».','cabinet/echanges','Envoyer les variables de décembre')
comme('cabinet/paie-et-dsn','Noter le nouveau dépôt','R18.2','Note le nouveau dépôt d’une DSN rejetée, avec sa date et son compte rendu.','cabinet/paie-et-dsn','Noter le dépôt')
n=0
for pid in sorted(set(R)|set(S)):
    f=P+pid+'.md'; s=open(f,encoding='utf-8').read(); i=s.index('\n### Sans effet\n') if '\n### Sans effet\n' in s else None
    a=s.index('## Boutons qui enregistrent'); fin=min(x for x in [s.find('\n### Sans effet',a),s.find('\n## ',a+5)] if x>0)
    deja=s[a:fin]
    add=[f'| {b} | {e} | {q} | {t} | {g} |' for b,e,q,t,g in R.get(pid,[]) if f'\n| {b} |' not in deja]
    s=s[:fin].rstrip('\n')+('\n'+'\n'.join(add) if add else '')+'\n'+s[fin:]; n+=len(add)
    if pid in S:
        m='\n### Sans effet\n\n'; new=[f'- {b}' for b in S[pid] if f'\n- {b}\n' not in s]
        if m in s: s=s.replace(m,m+''.join(x+'\n' for x in new),1)
        else:
            a=s.index('## Boutons qui enregistrent'); k=s.find('\n## ',a+5); s=s[:k].rstrip('\n')+'\n\n### Sans effet\n\n'+'\n'.join(new)+'\n'+s[k:]
        n+=len(new)
    open(f,'w',encoding='utf-8').write(s)
print(n)

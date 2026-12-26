import json,re,os,shutil
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
parts={x['id']:x for g in ('societe','cabinet','autres') for x in json.load(open(P+f'decoupage/{g}.json',encoding='utf-8'))['parties']}
def lit(i): return open(P+f'plan/{i}.md',encoding='utf-8').read()
def ecrit(i,s): open(P+f'plan/{i}.md','w',encoding='utf-8').write(s)
def desc(s,i):
    a=s.index('\n# ')+1; b=s.index('\n## Boutons qui l’ouvrent'); t=parts[i]['titre']; return s[:a]+f'# {t}\n\n{parts[i]["description"]}\n'+s[b:]
def ouvre(s,i):
    a=s.index('## Boutons qui l’ouvrent'); b=s.index('## Boutons qui enregistrent'); L=[f'- « {x["libelle"]} » ({x["sorte"]}) : {x["comptes"]}' for x in parts[i]['boutons']]; return s[:a]+'## Boutons qui l’ouvrent\n\n'+'\n'.join(L)+'\n\n'+s[b:]
def lignes(s,L,ote=()):
    a=s.index('| --- | --- | --- | --- | --- |',s.index('## Boutons qui enregistrent'))+len('| --- | --- | --- | --- | --- |'); b=s.find('\n\n',a); b=len(s) if b<0 else b
    c=[x for x in s[a:b].strip('\n').split('\n') if x and not any(x.startswith('| '+o+' |') for o in ote)]
    return s[:a]+'\n'+'\n'.join(L+c)+s[b:]
def sans(s,n):
    if '### Sans effet' not in s: return s
    a=s.index('### Sans effet')+len('### Sans effet\n\n'); return s[:a]+''.join(f'- {x}\n' for x in n if f'\n- {x}\n' not in s)+s[a:]
R='inscription-et-verification.md'
# inscription
i='acces/inscription'; s=ouvre(desc(lit(i),i),i)
s=lignes(s,['| Commencer l’essai gratuit | L3 | Crée la société avec sa place à zéro, ses établissements et le compte du propriétaire, note le dernier jour de l’essai et consomme la demande ; aucun courrier ne part et le SIREN n’est pas pris. | `societes`, `etablissements`, `periodes_activite`, `users`, `cabinets`, `demandes_inscription`, `place_documents`, `verifications_societe`, `echanges_interfaces` | comptes-et-equipe.md:29, comptes-et-equipe.md:31, inscription-et-verification.md:81, inscription-et-verification.md:87, emails-audit-fichiers.md:45 |',
 '| Quitter PILIQI | X2 | Fenêtre avec la double authentification et le nom retapé, au propriétaire seul : clôt l’inscription aussitôt et propose le choix d’effacer ou de garder. | `societes`, `users`, `sessions` | inscription-et-verification.md:48, inscription-et-verification.md:86, comptes-et-equipe.md:101 |'],['Confirmer et envoyer le courrier recommandé'])
ecrit(i,s)
# vérification de la société
i='societe/verification'; s=ouvre(desc(lit(i),i),i); s=lignes(s,[],['Confirmer']); ecrit(i,s)
# abonnement
T='`societes`, `factures_editeur`, `lignes_facture_editeur`, `paiements_factures_editeur`, `series_factures_editeur`, `moyens_paiement_abonnement`, `fonctions_societe`, `reglages_abonnement`, `users`, `verifications_societe`, `codes_confirmation`, `echanges_interfaces`'
i='societe/abonnement'; s=ouvre(desc(lit(i),i),i)
s=lignes(s,[f'| Payer 51,60 € et recevoir le courrier | N24.11 | Avec la case des conditions de l’abonnement, paie le premier mois ou l’année par carte ou prélèvement ; le paiement réussi émet sa facture, prend le SIREN, met fin à l’essai et fait partir le courrier et son code ; refusé, il ne prend ni n’envoie rien. | {T} | inscription-et-verification.md:25, inscription-et-verification.md:83, inscription-et-verification.md:89, inscription-et-verification.md:91, inscription-et-verification.md:92, abonnements.md:23 |',
 '| Payer 51,60 € | N24.11 | Le même geste quand aucune adresse n’est lisible : aucun courrier ne part, l’éditeur est prévenu et le dépôt de pièces s’ouvre dans « Vérification ». | '+T.replace(', `codes_confirmation`','')+' | inscription-et-verification.md:28, inscription-et-verification.md:83 |'])
ecrit(i,s)
# cabinet : demander le courrier
i='cabinet/verification'; s=ouvre(desc(lit(i),i),i)
s=lignes(s,['| Demander le courrier | R13.1 | Dans sa fenêtre, au propriétaire seul : prend le SIREN, met fin à l’essai et fait partir le courrier et son code, sans prix ni moyen de paiement. | `societes`, `codes_confirmation`, `verifications_societe`, `echanges_interfaces` | inscription-et-verification.md:25, inscription-et-verification.md:84, cabinets.md:30 |'])
ecrit(i,s)
# démonstration
os.makedirs(P+'retires',exist_ok=True)
if os.path.isfile(P+'plan/site-public/demonstration.md'): shutil.move(P+'plan/site-public/demonstration.md','/tmp/claude-0/s/776445562285/scratchpad/retires/demonstration-site-public.md')
print('fait')

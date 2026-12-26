import json
P='/tmp/claude-0/s/776445562285/scratchpad/plan-parties/'
parts={x['id']:x for x in json.load(open(P+'decoupage/autres.json',encoding='utf-8'))['parties']}
f=P+'plan/acces/inscription.md'; s=open(f,encoding='utf-8').read()
if '## Tâches' not in s:
    s=s.replace('\n## Écrans\n','\n## Tâches\n\n- `societes` : la tâche de l’essai gratuit envoie les e-mails (trois jours avant la fin, le jour où l’espace se bloque, sept jours avant la clôture), bloque l’espace à la fin de l’essai et clôt l’inscription trente jours après. (inscription-et-verification.md:48, inscription-et-verification.md:85, inscription-et-verification.md:86)\n\n## Écrans\n',1); open(f,'w',encoding='utf-8').write(s)
f=P+'plan/site-public/commencer.md'; s=open(f,encoding='utf-8').read(); a=s.index('\n# ')+1; b=s.index('\n## Boutons qui l’ouvrent'); x=parts['site-public/commencer']; s=s[:a]+f'# {x["titre"]}\n\n{x["description"]}\n'+s[b:]; open(f,'w',encoding='utf-8').write(s)
print(s[:900])

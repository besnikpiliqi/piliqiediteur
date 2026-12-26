import json,re,collections
OUT='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte'
out=[o for o in json.load(open('out_tmp.json')) if o['changement']]
ren={1:1,2:2,3:3,4:4,6:5,7:6,8:7,9:8,12:9,13:10,14:11}
def fix(c):
    c=re.sub(r'QR(\d+)',lambda m:'QR%d'%ren[int(m.group(1))],c)
    c=c.replace('Caisse (plus comprise d’office ; option 20 € HT par établissement, W27) : ','Caisse au comptoir (plus comprise d’office ; option 20 € HT par mois et par établissement, hors du plafond de 79 € ; étude W27) : ')
    c=c.replace('Les caisses entrent dans le forfait et dans sa remise','Les caisses entrent dans le montant payé et dans sa remise')
    return c
for o in out:
    c=fix(o['changement'])
    if c.startswith('Caisse au comptoir (plus') and 'À écrire' in c and 'formule' in c.split('À écrire',1)[1].replace('au même prix dans chaque formule',''):
        c+=' Adapter « formule » à la carte.'
    o['changement']=c
def rang(f):
    n=f.split('/')[-1]
    order=['abonnements-formules.md','abonnements.md']
    if '/.claude/rules/' in f: return (0, order.index(n) if n in order else 2, n)
    if n=='CLAUDE.md': return (1,0,n)
    if n=='feuille-de-route.md': return (2,0,n)
    if '/2-base-de-donnees/' in f: return (3,0 if n=='formules_abonnement.md' else 1,n)
    if n=='5-plan-de-construction.md': return (4,0,n)
    return (5,0,n)
out.sort(key=lambda o:(rang(o['fichier']),o['ligne'],o['_pos']))
# controle
cache={}
for o in out:
    L=cache.setdefault(o['fichier'],open(o['fichier'],encoding='utf-8').read().split('\n'))
    assert o['extrait'] in L[o['ligne']-1] and 0<len(o['extrait'])<=200, o
clean=[{k:o[k] for k in ('fichier','ligne','extrait','changement')} for o in out]
json.dump(clean,open(OUT+'/releve-regles.json','w'),ensure_ascii=False,indent=1)
Q=[
('QR1',"Les factures d'acompte comptent-elles dans les factures ? La règle actuelle les compte ; la carte (annotation du 19/12) dit qu'elles ne comptent pas et affirme à tort que `abonnements.md` le dit déjà.","Ne plus les compter, comme la page."),
('QR2',"« 1 compte » du forfait : en plus de celui du propriétaire ?","Oui : le propriétaire ne compte jamais, comme aujourd'hui (la comparaison de la page ne tombe juste qu'ainsi)."),
('QR3',"Plafond de 79 € sur un mois incomplet, une fonction ajoutée en cours de mois ou d'année ; comment la facture le montre.","Plafond au prorata des mêmes jours ; une ligne en déduction « Plafond de 79 € HT » ; les 15 % de l'année sur le prix plafonné (la page le dit)."),
('QR4',"Les prix gardés douze mois après la validation valent-ils pour le forfait, chaque fonction, chaque option, la caisse et le plafond ?","Oui."),
('QR5',"Société invitée par son cabinet : quelles fonctions sont pré-cochées ?","« Votre comptable » seul."),
('QR6',"Textes des refus et des cases grisées.","« Cette fonction n'est pas dans votre forfait. » avec « Ajouter « [fonction] » » ; cases grisées « Hors de votre forfait »."),
('QR7',"Avec « Votre comptable » sans « Comptabilité », le comptable lié ou déclaré peut-il télécharger l'export des écritures ?","Oui."),
('QR8',"Pour préparer la CA3, le cabinet demande-t-il chez le client « TVA en temps réel », « Charges » et « Votre comptable » ? Sans « TVA en temps réel », ni page « TVA » ni CA3 notée ?","Oui, comme la page."),
('QR9',"Retirer « Comptabilité » en gardant « Votre comptable » : que deviennent le lien et l'exercice ?","Le lien reste ; l'exercice devient « Tenue hors de PILIQI » au jour d'effet et « Tenue par mon cabinet » finit."),
('QR10',"Une « formule propre » (devis au-delà de 500 factures) devient quoi ?","Un « forfait propre » qui garde les fonctions prises ; les autres s'ajoutent au prix public."),
('QR11',"Le mot « forfait » désigne la base à 13 € dans la carte, et tout ce qui est payé d'avance dans les règles actuelles (et, une fois, dans la page).","« Forfait » : la base à 13 € ; le total payé d'avance : « abonnement du mois »."),
('QR12',"La caisse sécurisée (registre signé, clôtures, ticket Z) reste-t-elle comprise partout, même sans l'option caisse ? (question de l'étude W27)","Oui : l'obligation légale ne dépend pas de l'option."),
]
md=['# Relevé « règles » : ce qui dépend des quatre formules','',
'Source de vérité : `etude-w20/travail/carte/decision-editeur.md` et la page v8 (`carte-v8-texte.txt`). %d éléments, dans %d fichiers. Les lignes sont celles des fichiers au moment du relevé.'%(len(clean),len({o['fichier'] for o in clean})),'',
'Les points tranchés par aucune décision portent « (décision de Claude, option recommandée) » et renvoient à une question QR ci-dessous. Tout ce qui touche l\'abonnement d\'un cabinet attend l\'étude W28-abonnement : rien n\'y est inventé. Les lignes « Caisse au comptoir » viennent des propositions de l\'étude W27.','',
'## Questions à poser à l\'éditeur','']
for k,q,r in Q: md+=['- **%s.** %s Recommandé : %s (décision de Claude, option recommandée)'%(k,q,r)]
md+=['','## Défaut déjà présent, à corriger en passant','',
'- `administration-de-l-editeur.md`, ligne 32 : « au plus 480 factures en plus » et plus loin « au plus 490 en plus » (la règle est 480, devis au-delà de 500). Le plan de construction (lignes 2879 à 2906) porte encore « 30 à 490 » et « à partir de 500 » ou « plus de 510 ».','',
'## Règles à ajouter (étude W27, aucune ligne existante à changer)','',
'Textes proposés dans `etude-w20/travail/W27/propositions-regles.json` ; ils ne sont pas dans le JSON de ce relevé. À relire contre la carte (plafond de 79 € hors caisse, plus de formules).','',
'- `abonnements-formules.md`, en fin de fichier : « Caisse en option », ses écrans, et « Ce qui ne sert pas à une société » (qui parle de formules : à réécrire avec les fonctions).',
'- `caisse-et-clotures.md` : le bloc « Caisse en option » et ses points.',
'- `demonstration.md` : la démonstration avec et sans caisse.',
'- `isolation-espace-de-la-societe.md` : la lecture de l’état de la caisse de chaque établissement.',
'- `lois-a-relire.md` : « Caisse en option (lot qui la code) », point W27-1.','',
'## Fichiers du cabinet lus sans rien à relever','',
'- `echanges-cabinet-client.md` et `missions-du-cabinet.md` : aucun passage ne suppose une fonction que le client pourrait ne pas avoir.','',
'## Écartés du relevé (volontairement)','',
'- `formules_abonnement.md`, lignes 41 à 49 : couvertes par l’entrée de la ligne 40.',
'- Lignes d’options et de sources des idées 114 et 400 à 410 : couvertes par l’entrée de leur idée.',
'- « formule » au sens d\'un calcul, d\'un tableur ou d\'un hébergement (chambre et petit-déjeuner) : `prix-et-tva.md`, `hebergement-chantiers-location.md`, `catalogue.md` ligne 44, exports CSV et XLSX, barème du plan.',
'- « Complète » verbe (cahier des charges, « Complète l\'idée N »).',
'- Les formules des logiciels concurrents dans les études de sites.',
'- Les chemins `paths` en tête des fichiers de règles (à revoir seulement si un fichier est renommé).','']
base={'/home/user/piliqiediteur/':'','/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/':''}
g=collections.OrderedDict()
for o in clean: g.setdefault(o['fichier'],[]).append(o)
md+=['## Sommaire par fichier','','| Fichier | Éléments |','| --- | --- |']
for f,l in g.items(): md+=['| `%s` | %d |'%(f,len(l))]
for f,l in g.items():
    md+=['','## `%s` (%d)'%(f,len(l)),'']
    for o in l:
        md+=['- **ligne %d** : « %s »'%(o['ligne'],o['extrait'].strip().replace('\n',' ')),'  - %s'%o['changement']]
open(OUT+'/releve-regles.md','w',encoding='utf-8').write('\n'.join(md)+'\n')
print(len(clean),len(g))
for f,l in g.items(): print(len(l),f.split('/')[-1],end='; ')

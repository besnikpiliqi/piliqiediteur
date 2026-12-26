import re
p='/tmp/claude-0/s/776445562285/scratchpad/notes/notes/REPRISE-2026-11-23.md'; L=open(p,encoding='utf-8').read().split('\n')
def rep(deb,new,n=1):
    c=0
    for i,l in enumerate(L):
        if l.startswith(deb):
            L[i]=new(l) if callable(new) else new; c+=1
    print(c,deb[:60]); assert c==n
rep('**Base de données : finie.**',lambda l:l.replace('1 196 clés étrangères, 2 700 index','1 199 clés étrangères, 2 707 index').replace('commit 74f6dd9d','commit 0e25c70c'))
rep('**Site public en bleu**',lambda l:l.replace('1798239101-f1c6','1798244181-8de3'))
rep('- Une correction se fait dans `.../scratchpad/site-bleu',lambda l:l.replace('N9 et N11 : `src/legales.py src/legales-source` ; N10 et N12 : directement dans `src/pages/`','N9 à N12 : directement dans `src/pages/`, et la même phrase dans `src/legales-source/` pour N9 et N11'))
rep('- Aide du logiciel : 618',lambda l:l.replace('618 réponses','621 réponses').replace('318 pour un établissement, 275 pour la société','320 pour un établissement, 276 pour la société').replace('ECR112 à ECR118','ECR112 à ECR121'))
rep('- Refaire : `R/aide-logiciel/`',"- Refaire : `R/aide-logiciel/` : une réponse se change ou s'ajoute dans `retouches2.py` (`ENTIER`, `NEUVES`), puis `python3 -I retouches2.py`, `python3 -I assemble.py`, copie de `questions.json` dans `cahier/10-aide-du-logiciel/` ; `ecran/gen.py` redessine les pages N26.23 (à lancer une fois le guide accepté), `essais/menu.js <pages>`, `essais/recherche.js`, `contraste.js <dossier>`.\n- Guide « Faire sa comptabilité pas à pas » (demande de l'éditeur ; règles ECR119 à ECR121) : trente chapitres dans `R/aide-compta/chapitres/`, contrôle `python3 -I R/aide-compta/verif.py --tout`, dessin `python3 -I R/aide-logiciel/ecran/gen.py guide <dossier>` ; images `R/aide-compta/images/` à faire accepter. Accepté : pages dans la maquette, `cahier/10-aide-du-logiciel/guide-comptabilite.json`, table « Écrans » de `commun/aide-du-logiciel`, dossiers, maquette cliquable.")
rep('   - La société essaie quatorze jours',lambda l:l.replace('sans code, son premier paiement est rendu en entier',"sans code après trente jours, l'inscription est close, son premier paiement n'est jamais remboursé et la société écrit à l'éditeur (décision de l'éditeur, INS93) ; seule une inscription que PILIQI refuse lui-même rend ce paiement"))
rep('3. **Plan de PILIQI par partie',lambda l:l.replace('3 804 numéros','3 831 numéros'))
rep('- Question posée à l\'éditeur : la commission',"- Images à faire accepter, hors de la maquette : graphiques du tableau de bord (cinq, `R/graphiques/`, règles TDB92 à TDB97), écrans d'une société sans comptable (sept, `R/sans-comptable/`), guide de la comptabilité (quatre, `R/aide-compta/images/`). Acceptés, les écrans d'une société sans comptable demandent aussi leurs règles : 2035 préparée par le propriétaire (CCB62, avec PRO27, MIS48, ECR105), page « Pièces » de la société (CPT23, CPT59), modèles d'écritures et règles de banque de la société (équivalent de MET21 à MET31), éditions (CPT35), et des tables si besoin (liste fermée de 297).")
rep("- Question posée à l'éditeur (site, page « Cabinets », fil `d44e8f97","- Après ces accords, une seule vérification finale de tout, avec le réglage le plus fort (demande de l'éditeur) : site, écrans de la société, règles pour le code ; elle reçoit aussi `R/aide-logiciel/ecarts-ecrans.md` et les points des rédacteurs du guide.")
open(p,'w',encoding='utf-8').write('\n'.join(L))

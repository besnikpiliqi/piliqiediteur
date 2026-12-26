import sys; sys.path.insert(0,"/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W22")
from lib import *
M='methodes-du-cabinet.md'
def past(c,t): return '<span class="pastille pastille--%s"><span class="pastille__point"></span>%s</span>'%(c,t)
p='images-module-17/N17.1-cloture-etape-4-revision-visee'; s=lire(p)
ICO_ATT=re.search(r'<span class="liste13__icone liste13__icone--attention">(<svg.*?</svg>)</span>',s,re.S).group(1)
neuf=('<li><span class="liste13__icone liste13__icone--attention">'+ICO_ATT+'</span><span class="liste13__texte"><span><b>Feuille à revoir : Personnel</b></span><small>Les soldes ont changé depuis le visa du 03/12/2027 ; la feuille se vise de nouveau depuis le niveau 1, et la révision perd son visa de niveau 3.</small></span><span class="liste13__gestes">'+past('attention','À revoir')+'</span></li>')
i=s.index('</li><li><span class="liste13__icone liste13__icone--attention">')+5
s=s[:i]+neuf+s[i:]
s=rep(s,'<p class="petit13">Seul le signataire vise le niveau 3 (equipe-du-cabinet.md l. 28).</p>','<p class="petit13">Seul le signataire vise le niveau 3.</p>')
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · « Viser au niveau 3 » ouvre la fenêtre du visa ; une feuille « À revoir » se liste avec son nom ; le niveau 3 se donne une fois les cycles visés au niveau 2 et les comptes arrêtés, sans que l’arrêté des comptes attende jamais la révision (%s l. 49, l. 52 et l. 54 ; production-comptable-du-cabinet.md l. 36 ; equipe-du-cabinet.md l. 28).</li>'%M)
s=repl_li(s,'le résumé de la révision de R17.2','<li><b>Ajout</b> · le résumé de la révision de R17.2 : feuilles visées au niveau 2, feuille à revoir et visa de niveau 3, que le signataire donne seul (%s l. 49 et l. 52 ; equipe-du-cabinet.md l. 28).</li>'%M)
ecrire(p,s)
# ---------- N17.6
p='images-module-17/N17.6-lettre-de-mission-modele-et-rubriques'; sauve(p); s=lire(p)
ICO_OK=re.search(r'<span class="liste13__icone liste13__icone--ok">(<svg.*?</svg>)</span>',s,re.S).group(1)
def rub(t,sm,ok=True):
    return ('<li><span class="liste13__icone liste13__icone--ok">'+ICO_OK+'</span><span class="liste13__texte"><span><b>%s</b></span><small>%s</small></span><span class="liste13__gestes">%s</span></li>'%(t,sm,past('ok','Remplie')))
s=rep(s,'Le modèle du cabinet</h2>','D’après le modèle « Présentation et paie » du 01/12/2027</h2>')
s=rep(s,'<p class="petit13">Le modèle du cabinet, rubriques remplies depuis le dossier. Un champ vide se signale avant la signature (equipe-du-cabinet.md l. 61).</p>','<p class="petit13">Les textes de la version du modèle en vigueur, copiés dans la lettre : ils s’y changent tant qu’elle n’est pas signée. Un champ vide se signale avant la signature.</p>')
# rubriques de NP 2300, A4 qui manquaient, après « Nature et objectif de la mission de présentation »
k=s.index('<b>Nature et objectif de la mission de présentation</b>'); k2=s.index('</li>',k)+5
ajout=(rub('Responsabilités de chacun','Le client et le cabinet répondent chacun de leurs travaux ; renvoi au code de déontologie et à la norme')
 +rub('Limites des diligences','Ni contrôle de la réalité et de l’exhaustivité des opérations, ni inventaires physiques, ni appréciation du contrôle interne')
 +rub('Responsabilité de l’entité sur les informations','L’entité répond de la fiabilité, de l’exhaustivité et de l’exactitude des informations fournies')
 +rub('Conclusion par une attestation','Attestation sur la cohérence et la vraisemblance des comptes')
 +rub('Conditions générales','Conditions générales du cabinet, version du modèle'))
s=s[:k2]+ajout+s[k2:]
s=rep(s,'<small>Standard · enregistré le 28/11/2027</small>','<small>Faible · Vigilance standard · enregistré le 28/11/2027</small>')
s=rep(s,'<a class="bouton bouton--secondaire" href="#"><svg class="i" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12.75l6 6 9-13.5"/></svg>Enregistrer le brouillon</a>' if False else '>Enregistrer le brouillon</a>','>Enregistrer le brouillon</a><a class="bouton bouton--secondaire" href="#">Repartir du modèle</a>')
# bande
d,f=li_de(s,'les rubriques du modèle (identité')
t=s[d:f].replace('equipe-du-cabinet.md l. 61','equipe-du-cabinet.md l. 67').replace('(identité, tableau de l’Ordre, client, missions, droits et obligations, règles de l’Ordre, mandat et télétransmission, durée, honoraires et budget, article 163, article 28 du RGPD, et pour la présentation des comptes nature, référentiel, répartition, fraudes)','(identité, tableau de l’Ordre, client, missions, droits et obligations, règles de l’Ordre, mandat et télétransmission, durée, honoraires et budget, article 163, article 28 du RGPD, et pour la présentation des comptes nature et objectif, responsabilités de chacun, limites des diligences, responsabilité de l’entité sur les informations, conclusion par une attestation, référentiel, répartition, fraudes, puis les conditions générales)')
s=s[:d]+t+s[f:]
assert 'l. 61' not in s[s.index('<aside'):s.index('</aside>')], 'l. 61 reste'
d,f=li_de(s,'les préalables : identification du client')
t=s[d:f].replace('equipe-du-cabinet.md l. 63','equipe-du-cabinet.md l. 30 et l. 66')
s=s[:d]+t+s[f:]
s=li_en_tete(s,'<li><b>Corrigé le 20/12/2026</b> · le titre dit le modèle suivi (« D’après le modèle « Présentation et paie » du 01/12/2027 ») ; s’ajoutent les rubriques de NP 2300, A4 qui manquaient (responsabilités de chacun, limites des diligences, responsabilité de l’entité sur les informations, conclusion par une attestation) et les conditions générales ; « Repartir du modèle » recopie dans la lettre les textes du modèle en vigueur ; le niveau de risque dit « Faible · Vigilance standard » (%s l. 57 à 61 ; equipe-du-cabinet.md l. 30 et l. 67).</li>'%M)
ecrire(p,s)
print('ok')

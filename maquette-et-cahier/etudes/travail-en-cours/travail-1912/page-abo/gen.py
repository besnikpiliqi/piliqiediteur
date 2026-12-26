import os, re, shutil, html, json
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
ICI = '/tmp/claude-0/s/776445562285/scratchpad/page-abo/'
SECTIONS = [
 ('avant', '1. Premières étapes, avant la validation', 'Le propriétaire vient de s’inscrire et se connecte. Il choisit sa formule dans ses premières étapes. Rien n’est facturé avant la validation, et il peut changer son choix jusque-là.', [
   ('images-module-24', 'E24.8-premieres-etapes-rien-n-est-facture', 'Premières étapes : le bandeau dit que rien n’est facturé avant la validation.'),
   ('images-module-24', 'N24.11-premieres-etapes-votre-formule', 'Le bloc « Votre formule » : les quatre formules, « Ce qu’il vous faut », chaque mois ou à l’année, le nombre de factures, le total.'),
   ('images-module-24', 'E24.9-conditions-generales-abonnement', 'Les conditions de l’abonnement, acceptées avant la validation et avant tout paiement.'),
   ('images-module-24', 'E24.5-creation-derniere-etape-avant-la-validation', 'Création d’un établissement avant la validation : rien n’est facturé.'),
 ]),
 ('validation', '2. La validation : l’abonnement commence', 'Le code du courrier saisi, la société est validée. L’abonnement commence ce jour-là et le propriétaire enregistre son moyen de paiement.', [
   ('images-module-24', 'E24.1-verification-validee-abonnement-proprietaire', '« Votre abonnement commence » : ce que voit le propriétaire à la validation.'),
   ('images-module-24', 'N24.3-fenetre-carte', 'Enregistrer une carte.'),
   ('images-module-24', 'N24.3-fenetre-prelevement-sepa', 'Ou un prélèvement SEPA.'),
   ('images-module-24', 'N24.9-enregistrement-en-cours', 'Retour sur PILIQI : l’enregistrement est en cours.'),
   ('images-module-24', 'N24.9-moyen-enregistre', 'Le moyen de paiement est enregistré.'),
 ]),
 ('page', '3. La page « Abonnement »', 'Dans le menu de la société, le propriétaire suit son abonnement : sa formule, ce que coûte le mois, ses factures de PILIQI.', [
   ('images-module-24', 'E24.4-menu-societe-abonnement', 'L’entrée « Abonnement » du menu de la société.'),
   ('images-module-24', 'N24.1-abonnement-actif', 'La page « Abonnement » : formule, options, montant prévu du mois, moyen de paiement, prochaine facture.'),
   ('images-module-24', 'N24.12-a-faire-nombre-de-factures', '« À faire » : 16 factures sur les 20 du mois.'),
   ('images-module-24', 'N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du', 'L’onglet « Factures de PILIQI ».'),
   ('images-module-24', 'N24.6-facture-de-l-annee', 'Une facture de PILIQI : l’année payée d’avance.'),
   ('images-module-24', 'N24.3-regler-maintenant-choix', '« Régler maintenant » une facture due.'),
 ]),
 ('changer', '4. Changer ensuite : formule, options, mois ou année', 'Après la validation, le propriétaire change seul par « Changer votre formule et vos options ». Monter prend effet le jour même. Baisser prend effet le 1er du mois suivant, ou à la fin de l’année payée, et s’annule jusque-là. Passer à l’année prend effet le 1er du mois suivant ; revenir au mois, à la fin de l’année payée.', [
   ('images-module-24', 'N24.10-changer-votre-formule-fenetre', 'La fenêtre « Changer votre formule et vos options » : ici, moins de factures par mois, dès le 1er du mois suivant.'),
   ('images-module-24', 'N24.10-changer-votre-formule-sous-la-complete', 'Baisser de la Complète à l’Étendue : la fenêtre dit tout ce qui change ce jour-là.'),
   ('images-module-24', 'N24.1-abonnement-baisse-a-venir', 'Une baisse à venir : le bandeau la rappelle et « Annuler ce changement » l’annule jusqu’au 1er.'),
   ('images-module-24', 'N24.10-prendre-plus-de-factures-a-l-annee', 'Monter en payant à l’année : plus de factures, le jour même.'),
   ('images-module-24', 'N24.13-passer-a-l-annee-fenetre', '« Passer à l’année », 15 % de moins, dès le 1er du mois suivant.'),
   ('images-module-24', 'N24.1-abonnement-a-l-annee', 'La page « Abonnement » d’une société qui paie à l’année.'),
   ('images-module-24', 'N24.13-revenir-au-mois-fenetre', '« Revenir au paiement chaque mois », à la fin de l’année payée.'),
   ('images-module-24', 'N24.1-abonnement-annee-qui-se-renouvelle', 'L’année se renouvelle d’elle-même : elle est annoncée un mois avant, avec son montant.'),
   ('images-module-24', 'E24.5-creation-derniere-etape-apres-la-validation', 'Ajouter un établissement après la validation : son coût est montré avant de le créer.'),
 ]),
 ('fin', '5. Résilier et réactiver', 'La résiliation se fait en ligne, à tout moment, sans frais ni préavis.', [
   ('images-module-24', 'N24.4-resilier-fenetre', 'Résilier l’abonnement.'),
   ('images-module-24', 'N24.5-reactiver-fenetre', 'Réactiver l’abonnement.'),
 ]),
 ('cabinet', '6. Société invitée par son cabinet', 'Invitée par son cabinet, la société choisit sa formule sur la page de l’invitation (la Complète proposée d’office). Elle naît validée, sans courrier.', [
   ('images-module-13', 'N13.5-invitation-du-cabinet', 'La page de l’invitation, avec le choix de la formule.'),
   ('images-module-13', 'N13.5-invitation-du-cabinet-votre-abonnement-commence', 'L’invitation acceptée : l’abonnement commence.'),
   ('images-module-24', 'N24.11-societe-invitee-par-son-cabinet', 'Ses premières étapes : la société est déjà validée, sans choix de formule.'),
 ]),
]
os.makedirs(ICI + 'img', exist_ok=True)
os.makedirs(ICI + 'prev', exist_ok=True)
from PIL import Image


def apercu(src, dst):
    im = Image.open(src).convert('RGB')
    w, h = im.size
    px = im.load()

    def bleu(y):
        n = 0
        for x in range(0, w, 16):
            r, g, b = px[x, y]
            if b > r + 6 and b > 195:
                n += 1
        return n / (w / 16)
    fin, vu = 0, False
    for y in range(0, min(h, 2400), 2):
        f_ = bleu(y)
        if f_ > 0.6:
            vu = True
        elif vu and f_ < 0.2:
            fin = y
            break
    bas = min(h, fin + 2000)
    im.crop((0, fin, w, bas)).resize((1280, (bas - fin) // 2)).save(dst, 'WEBP', quality=82)

fichiers = {}
blocs = []
total = 0
nb = 0
for cle, titre, chapeau, items in SECTIONS:
    cartes = []
    for dos, nom, legende in items:
        p1d = EC + 'images-module-1d/%s-%s' % (dos, nom)
        p = p1d if os.path.exists(p1d + '.html') else EC + dos + '/' + nom
        a_part = p == p1d
        src = p + '-clair-1280.webp'
        assert os.path.exists(src), src
        dst = 'img/%s.webp' % nom
        shutil.copyfile(src, ICI + dst)
        fichiers[dst] = ICI + dst
        prev = 'prev/%s.webp' % nom
        apercu(ICI + dst, ICI + prev)
        fichiers[prev] = ICI + prev
        total += os.path.getsize(src)
        nb += 1
        ti = re.search(r'<title>([^<]*)', open(p + '.html', encoding='utf-8').read()).group(1)
        code = nom.split('-')[0]
        cartes.append('<figure class="ecran"><figcaption><span class="code">%s</span><b>%s</b><span class="leg">%s</span>%s</figcaption>'
                      '<a href="%s" class="img"><img src="%s" alt="%s" loading="lazy"></a></figure>' % (
            html.escape(code), html.escape(html.unescape(ti)), html.escape(legende),
            '<span class="apart">corrigé sur sa page à part</span>' if a_part else '', dst, prev, html.escape(html.unescape(ti))))
    blocs.append('<section id="%s"><h2>%s</h2><p class="chapeau">%s</p><div class="grille">%s</div></section>' % (cle, html.escape(titre), html.escape(chapeau), ''.join(cartes)))
gab = open(ICI + 'gabarit.html', encoding='utf-8').read()
out = gab.replace('{{SECTIONS}}', '\n'.join(blocs)).replace('{{NB}}', str(nb))
open(ICI + 'parcours-abonnement.html', 'w', encoding='utf-8').write(out)
json.dump(fichiers, open(ICI + 'fichiers.json', 'w'), ensure_ascii=False, indent=0)
print(nb, 'écrans', round(total / 1e6, 1), 'Mo')

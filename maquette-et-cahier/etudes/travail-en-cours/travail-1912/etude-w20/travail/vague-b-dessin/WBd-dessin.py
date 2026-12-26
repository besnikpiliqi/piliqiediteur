# Dessin du lot WBd : repart toujours de la copie « avant » ; n'écrit une page que si son contenu change.
import json, os, re, shutil
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
AV = W + 'travail/vague-b-dessin/avant/WBd/'
D = json.load(open(W + 'lots/WBd.json', encoding='utf-8'))
E = {e['id']: e for e in D['pages_a_corriger']}

def lire(f):
    with open(f, encoding='utf-8') as h:
        return h.read()

def ecrire(f, s):
    if os.path.isfile(f) and lire(f) == s:
        print('inchangé', f[len(EC):]); return
    with open(f, 'w', encoding='utf-8') as h:
        h.write(s)
    print('écrit', f[len(EC):])

def rempl(s, a, b, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('attendu %d, trouvé %d : %r' % (n, c, a[:120]))
    return s.replace(a, b)

def avant(ident):
    c = E[ident]['chemin']
    d = AV + c.replace('/', '__')
    os.makedirs(AV, exist_ok=True)
    if not os.path.exists(d):
        shutil.copy2(EC + c, d)
    return lire(d)

def li_entier(s, debut_texte, nouveau):
    """Remplace la ligne <li> unique de la bande qui contient debut_texte par <li>nouveau</li>."""
    lis = [x for x in re.findall(r'<li\b[^>]*>(?:(?!</li>).)*</li>', s, re.S) if debut_texte in x]
    if len(lis) != 1:
        raise SystemExit('ligne de bande : %d pour %r' % (len(lis), debut_texte))
    return rempl(s, lis[0], '<li>' + nouveau + '</li>')

def changee(s, ident):
    ajout = ''.join('<li><b>Changé</b> · %s</li>' % x.split(' · ', 1)[1] for x in E[ident]['ligne_changee_proposee'])
    return rempl(s, '</li></ul></aside>', '</li>' + ajout + '</ul></aside>')

def demarquer(s):
    """Ôte les marques de travail héritées, hors de la bande : classes ajout, correction et leurs modificateurs, data-etiquette."""
    def tag(m):
        t = m.group(0)
        c = re.search(r'\sclass="([^"]*)"', t)
        if not c:
            return t
        mots = c.group(1).split()
        gardes = [x for x in mots if x in ('ajout--inline', 'ajout--sans-marge') or not re.fullmatch(r'(?:ajout|correction)(?:-col|-ligne|--[a-z-]+)?', x)]
        if len(gardes) == len(mots):
            return t
        t = t.replace(c.group(0), ' class="%s"' % ' '.join(gardes) if gardes else '')
        return re.sub(r'\sdata-etiquette="[^"]*"', '', t)
    morceaux = re.split(r'(<aside\b[^>]*class="annotation".*?</aside>|<style\b.*?</style>|<script\b.*?</script>)', s, flags=re.S)
    return ''.join(x if i % 2 else re.sub(r'<[a-zA-Z][^<>]*>', tag, x) for i, x in enumerate(morceaux))

def fin(ident, s):
    ecrire(EC + E[ident]['chemin'], changee(demarquer(s), ident))

PIED = 'Cet e-mail est envoyé par PILIQI aux comptes de la société qui lisent son abonnement ; il ne contient aucun lien de suivi.'
CHANGEMENT = 'Le plafond du forfait et des fonctions passe à'

# C1 : « À faire » du changement de prix
s = avant('WBd-C1')
s = li_entier(s, 'est une nouvelle formule datée', '<b>D6</b> · un nouveau prix est une nouvelle ligne de prix datée, annoncée trois mois avant ; jusque-là la résiliation est sans frais (abonnements.md l. 82).')
s = li_entier(s, '« La formule Complète', '<b>Changé</b> · l’annonce porte sur le plafond du forfait et des fonctions, à 84,00 € HT par mois, les options ne changeant pas ; l’étiquette Prix fictif reste : le prix à venir est un exemple (abonnements-formules.md l. 54 ; abonnements.md l. 82)')
s = rempl(s, 'La formule Complète passe à 84,00 € HT par mois, vos options ne changeant pas ;',
          CHANGEMENT + ' 84,00 € HT par mois, vos options ne changeant pas ;')
fin('WBd-C1', s)

# C2 : les conditions changent
s = avant('WBd-C2')
s = rempl(s, 'Le prix de la formule Complète passe à <b>84,00 € HT</b> par mois', CHANGEMENT + ' <b>84,00 € HT</b> par mois')
s = li_entier(s, 'quatre formules', '<b class="marque marque--correction">Correction proposée</b> · <b>E24.9</b> · L’écran annonçait encore le prix unique d’avant le forfait et les fonctions ; un prix qui change (forfait, fonction, plafond, option ou commission de chaque paiement en ligne) est une nouvelle ligne de prix datée, annoncée trois mois avant. Proposé : « ' + CHANGEMENT + ' 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas ». Elle s’applique, sauf si vous dites non ; si vous dites non, l’écran reste tel qu’il est et la règle se revoit (abonnements.md l. 82 ; abonnements-formules.md l. 54 ; ecrans.md l. 17 (l’écran de la maquette unique reste tel quel, sa correction va sur une page à part)).')
s = li_entier(s, '« Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 ; vos options ne changent pas. »', '<b>Changé</b> · le message annonce le plafond à venir, 84,00 € HT par mois, les options ne changeant pas ; l’étiquette Prix fictif reste : le prix à venir est un exemple (abonnements-formules.md l. 54 ; abonnements.md l. 82)')
fin('WBd-C2', s)

# C3, C4 : votre facture
for i in ('WBd-C3', 'WBd-C4'):
    s = rempl(avant(i), '<b>308,12 € TTC,</b>', '<b>320,12 € TTC,</b>')
    if i == 'WBd-C4':
        s = rempl(s, '(abonnements.md l. 53 ; abonnements.md l. 87).', '(abonnements.md l. 53 ; abonnements.md l. 60).')
    fin(i, s)

# C5 : le prix change
s = avant('WBd-C5')
s = rempl(s, 'Le prix de votre formule Complète change le <b>01/04/2028</b> ; vos options ne changent pas :',
          'Le prix du plafond de votre abonnement change le <b>01/04/2028</b> ; vos fonctions et vos options ne changent pas :')
s = rempl(s, 'Aujourd’hui : <b>79,00 € HT</b> (94,80 € TTC à 20 %) par mois',
          'Aujourd’hui : plafond de <b>79,00 € HT</b> (94,80 € TTC à 20 %) par mois')
s = rempl(s, 'À partir du 01/04/2028 : <b>84,00 € HT</b> (100,80 € TTC à 20 %) par mois ; votre abonnement passe de 245,00 € HT à 250,00 € HT par mois</p></div>',
          'À partir du 01/04/2028 : plafond de <b>84,00 € HT</b> (100,80 € TTC à 20 %) par mois ; votre abonnement passe de 255,00 € HT à 258,00 € HT par mois</p></div><p>Votre forfait et vos huit fonctions, 82,00 € HT par mois, passent alors sous le plafond. <span class="p24-fictif">Prix fictif</span></p>')
if '.p24-fictif' not in s:
    raise SystemExit('style .p24-fictif absent de EM24.11')
s = li_entier(s, '« Le prix de votre formule', '<b>Changé</b> · l’e-mail dit le changement du prix du plafond, les fonctions et les options ne changeant pas (abonnements.md l. 82 ; abonnements-formules.md l. 54)')
fin('WBd-C5', s)

# C6 : fonctions ou options changées (Boulangerie des Quais)
s = avant('WBd-C6')
s = rempl(s, '<title>E-mail : votre abonnement change</title>', '<title>E-mail : fonctions ou options changées</title>')
s = rempl(s, '« E-mail : votre abonnement change »', '« E-mail : fonctions ou options changées »')
a = s.index('<div class="p21-mail__enc">'); b = s.index('</article>')
s = s[:a] + ('<div class="p21-mail__enc">E-mail envoyé le 16/12/2027 au propriétaire</div><article aria-label="E-mail" class="p21-mail">'
    '<div class="p21-mail__ent"><span>De : <b>PILIQI</b> &lt;ne-pas-repondre@piliqi.example&gt;</span><span>À : <b>E. Collin</b> &lt;gerance@boulangerie-des-quais.example&gt;</span><span>Objet : <b>Vos fonctions ou vos options ont changé</b></span></div>'
    '<div class="p21-mail__corps"><p>Bonjour E. Collin,</p><p>Vos fonctions ou vos options ont changé le <b>16/12/2027</b>.</p>'
    '<div class="p24-bloc-mail"><p>Fonction ajoutée : <b>Votre comptable</b>, 15,00 € HT par mois</p><p>Fonction retirée : aucune</p></div>'
    '<div class="p24-bloc-mail"><p>Avant : 67,00 € HT (80,40 € TTC) par mois</p><p>Depuis le 16/12/2027 : <b>82,00 € HT</b> (98,40 € TTC) par mois</p></div>'
    '<a class="p21-mail__btn" href="#">Voir mon abonnement</a></div><div class="p21-mail__pied">' + PIED + '</div>') + s[b:]
fin('WBd-C6', s)

# C7 : l'année qui se renouvelle
s = avant('WBd-C7')
s = rempl(s, '<div class="p24-bloc-mail"><p>846,60 € HT, 1 015,92 € TTC, pour douze mois payés d’avance et non remboursés.</p></div>',
          '<div class="p24-bloc-mail"><p>867,00 € HT, 1 040,40 € TTC, pour douze mois payés d’avance et non remboursés.</p></div>'
          '<p>Ce que comprend l’année :</p><div class="p24-bloc-mail"><p>Le forfait</p>'
          '<p>Vos huit fonctions : TVA en temps réel, Charges, Chiffres clés, Trésorerie, Stockage, Devis en ligne, Comptabilité, Votre comptable</p>'
          '<p>30 factures en plus, soit 50 par mois</p></div>'
          '<p>Plafond de 79 € HT par mois sur le forfait et les fonctions, et 15 % de moins pour le paiement à l’année.</p>')
fin('WBd-C7', s)

# C8 à C15 : montants des e-mails de l'impayé
for i, a, b in (('WBd-C8', '294,00 € TTC', '306,00 € TTC'), ('WBd-C9', '294,00 € TTC', '306,00 € TTC'),
                ('WBd-C10', '294,00 € TTC', '306,00 € TTC'), ('WBd-C11', '270,00 € TTC</b> après', '282,00 € TTC</b> après'),
                ('WBd-C12', '245,28 € TTC</b> restent dus', '274,48 € TTC</b> restent dus'),
                ('WBd-C13', '270,00 € TTC</b>, échus', '282,00 € TTC</b>, échus'),
                ('WBd-C14', '100,80 € TTC</b> (facture', '112,80 € TTC</b> (facture'),
                ('WBd-C15', ': 245,28 € TTC. Votre', ': 274,48 € TTC. Votre')):
    s = rempl(avant(i), a, b)
    if i == 'WBd-C13':
        s = rempl(s, 'est dit dans l’e-mail (abonnements.md l. 66).', 'est dit dans l’e-mail (abonnements.md l. 74).')
    if i == 'WBd-C14':
        s = rempl(s, '(abonnements.md l. 63 ; abonnements.md l. 66).', '(abonnements.md l. 63 ; abonnements.md l. 74).')
        s = li_entier(s, 'la Complète et 1 compte en plus', '<b>Changé</b> · montant de la facture de septembre, 112,80 € TTC : le forfait et les huit fonctions au plafond, et 3 comptes en plus (abonnements-formules.md l. 54)')
    fin(i, s)

# C16 : bandeau du changement de prix
s = avant('WBd-C16')
s = rempl(s, '<div>Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028.',
          '<div>' + CHANGEMENT + ' 84,00 € HT par mois le 01/04/2028.')
s = li_entier(s, '« Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028. »', '<b>Changé</b> · le bandeau annonce le plafond à venir, 84,00 € HT par mois ; son étiquette Prix fictif reste : le prix à venir est un exemple (abonnements-formules.md l. 54 ; abonnements.md l. 82)')
s = rempl(s, '</head>', '<style>@media (max-width:640px){main.main{max-height:5900px;overflow:hidden}}</style></head>')
fin('WBd-C16', s)

# C17 : 80 % des factures de l'année
s = avant('WBd-C17')
s = rempl(s, 'E-mail : 16 factures sur 20', 'E-mail : 192 factures sur 240', 2)
s = rempl(s, 'e-mail du 24/11/2027 à S. Renaud : 16 factures sur 20', 'e-mail du 21/09/2027 à S. Renaud : 192 factures sur les 240 de l’année', 2)
s = rempl(s, 'E-mail envoyé le 24/11/2027 au propriétaire', 'E-mail envoyé le 21/09/2027 au propriétaire')
s = rempl(s, 'Objet : <b>16 factures sur les 20 de votre forfait</b>', 'Objet : <b>192 factures sur les 240 de votre année</b>')
s = rempl(s, 'Vos factures ce mois-ci : <b>16 sur 20</b> au 24/11/2027.', 'Vos factures de l’année : <b>192 sur 240</b> au 21/09/2027.')
fin('WBd-C17', s)

# C18 : première facture au-delà de l'année
s = avant('WBd-C18')
s = rempl(s, 'e-mail du 27/11/2027 à S. Renaud : première facture au-delà', 'e-mail du 26/10/2027 à S. Renaud : première facture au-delà des 240 de l’année', 2)
s = rempl(s, 'E-mail envoyé le 27/11/2027 au propriétaire', 'E-mail envoyé le 26/10/2027 au propriétaire')
s = rempl(s, 'Objet : <b>votre première facture au-delà de 20 ce mois-ci</b>', 'Objet : <b>votre première facture au-delà des 240 de votre année</b>')
s = rempl(s, 'Vos factures ce mois-ci : <b>21 sur 20</b> au 27/11/2027.', 'Vos factures de l’année : <b>241 sur 240</b> au 26/10/2027.')
s = rempl(s, 'sur une facture du 01/12/2027.', 'sur une facture du 01/11/2027.')
fin('WBd-C18', s)

# Écrans nouveaux, sur les modèles corrigés ci-dessus
def nouveau(chemin, modele, titre, bande, enc, objet, texte):
    s = lire(EC + modele)
    t0 = re.search(r'<title>(.*?)</title>', s).group(1)
    s = rempl(s, '<title>%s</title>' % t0, '<title>%s</title>' % titre)
    s = rempl(s, '« %s »' % t0, '« %s »' % titre)
    a = s.index('<ul class="annotation__liste">'); b = s.index('</ul></aside>')
    s = s[:a] + '<ul class="annotation__liste">' + ''.join('<li>%s</li>' % x for x in bande) + s[b:]
    a = s.index('<div class="p21-mail__enc">'); b = s.index('</article>')
    s = s[:a] + ('<div class="p21-mail__enc">%s</div><article aria-label="E-mail" class="p21-mail">'
        '<div class="p21-mail__ent"><span>De : <b>PILIQI</b> &lt;ne-pas-repondre@piliqi.example&gt;</span><span>À : <b>E. Collin</b> &lt;gerance@boulangerie-des-quais.example&gt;</span><span>Objet : <b>%s</b></span></div>'
        '<div class="p21-mail__corps"><p>Bonjour E. Collin,</p><div class="p24-bloc-mail"><p>%s</p></div>'
        '<a class="p21-mail__btn" href="#">Ajouter « Stockage »</a></div><div class="p21-mail__pied">%s</div>') % (enc, objet, texte, PIED) + s[b:]
    ecrire(EC + chemin, s)

REFUS = '<b>Ajout</b> · refus : l’administrateur qui a accès à tous les établissements reçoit le même texte sans bouton, avec « Seul le propriétaire change les fonctions et les options. » (place-des-documents.md l. 21).'
nouveau('images-module-24/EM24.17-email-place-des-documents-a-80.html', E['WBd-C17']['chemin'],
        'E-mail : place des documents déposés à 80 %',
        ['<b class="marque marque--nouveau">Nouvel écran</b> · E-mail : place des documents déposés à 80 % : envoyé le 13/12/2027 à E. Collin, propriétaire de SARL Boulangerie des Quais, quand la place utilisée atteint 80 % de la place comprise (place-des-documents.md l. 21).',
         '<b>Ajout</b> · texte de l’alerte et bouton « Ajouter « Stockage » » au propriétaire, une seule fois par seuil, sans nommer d’établissement (place-des-documents.md l. 21).',
         '<b>Ajout</b> · vide : sous 80 % de la place comprise, aucun e-mail (place-des-documents.md l. 21).',
         REFUS],
        'E-mail envoyé le 13/12/2027 au propriétaire', 'Vos documents déposés occupent 819,2 Mo sur 1 Go',
        'Vos documents déposés occupent 819,2 Mo sur 1 Go compris. Au-delà, vos nouveaux dépôts seront refusés ; rien ne s’efface.')
nouveau('images-module-24/EM24.18-email-place-des-documents-pleine.html', E['WBd-C18']['chemin'],
        'E-mail : place des documents déposés pleine',
        ['<b class="marque marque--nouveau">Nouvel écran</b> · E-mail : place des documents déposés pleine : envoyé le 10/01/2028 à E. Collin, propriétaire de SARL Boulangerie des Quais, au premier envoi refusé faute de place (place-des-documents.md l. 21).',
         '<b>Ajout</b> · texte de l’alerte, le même que le bandeau de la page « Abonnement », et bouton « Ajouter « Stockage » » au propriétaire, sans nommer d’établissement (place-des-documents.md l. 21).',
         REFUS],
        'E-mail envoyé le 10/01/2028 au propriétaire', 'La place de vos documents déposés est pleine',
        'La place de vos documents déposés est pleine : un envoi a été refusé. Rien ne s’efface ; les documents faits par PILIQI et les factures électroniques reçues continuent sans limite.')

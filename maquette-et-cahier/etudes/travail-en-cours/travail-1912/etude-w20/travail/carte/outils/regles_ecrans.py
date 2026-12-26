# Règles de classement des écrans (utilisées par generer.py)
# action : modifier | retirer | attend W28 | aucun changement | écarté
R = []
def r(motif, famille, montre, changement, action='modifier', nouveaux=()):
    R.append((motif, famille, montre, changement, action, list(nouveaux)))

ABO = ('Page « Abonnement » : « Formule [nom] » et sa phrase, prix par mois ou à l’année, « avec 1 établissement, 3 comptes et 20 factures compris », '
       'vos options, lignes « Ce mois-ci », « Changer votre formule et vos options ».')
CH_ABO = ('Remplacer la formule par « Forfait » (13 € HT) et la liste des fonctions prises avec leur prix, avec la ligne du plafond de 79 € quand il joue ; '
          '« 1 compte compris » au lieu de 3 ; ajouter la caisse par établissement à caisse ouverte (20 € HT, W27), hors plafond ; renommer le bouton (Q1) ; '
          'recalculer tous les montants (HT, TVA, TTC).')

# ---------- Cabinet : attend la page dédiée (W28) ----------
r(r'N24\.1-abonnement-cabinet|N24\.1-fenetre-changer-votre-formule-vos-options-cabine|N24\.1-fenetre-passer-annee-cabinet|N24\.1-fenetre-resilier-abonnement-cabinet|N24\.1-onglet-factures-piliqi-cabinet|N24\.1-retrait-invitation-envoyee-cabinet|N24\.2-fenetre-changer-moyen-paiement-cabinet', 'Abonnement d’un cabinet',
  'Abonnement du cabinet (Cabinet Exemple) : formule, prix, fenêtres « Changer votre formule et vos options », passer à l’année, résilier, factures de PILIQI.',
  'Remplacé par la page d’abonnement dédiée aux cabinets (étude W28) : jamais de caisse ni de « Votre comptable » ; plus de formule. Rien à dessiner avant W28.', 'attend W28')
r(r'R24\.2-accueil', 'Abonnement d’un cabinet', 'Accueil du cabinet avec le bandeau « Ajoutez un moyen de paiement à votre abonnement » ou l’entrée « Abonnement » ; aucune formule nommée.', 'Suit la page d’abonnement des cabinets (W28).', 'attend W28')
r(r'R24\.1-inviter|R24\.1-dossiers', 'Abonnement d’un cabinet',
  'Invitation d’un client (« Votre client paie son propre abonnement… le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office »).',
  '« le lien avec votre cabinet est dans « Votre comptable », que PILIQI lui coche d’office » (Q4).', 'modifier')
r(r'R25\.2-menu-du-cabinet|N26\.[234]|R26\.[12]-', 'Abonnement d’un cabinet',
  'Écran de l’espace du cabinet qui porte le bandeau ou l’entrée « Abonnement » du cabinet (aucune formule nommée).',
  'Aucun changement de formule à l’écran ; l’entrée et le bandeau suivent la page d’abonnement des cabinets (W28).', 'attend W28')

# ---------- Page Abonnement de la société ----------
r(r'N24\.1-abonnement-formule-propre', 'Page « Abonnement »', 'Formule propre à une société (SAS Logistique Rivage), 800 factures, « au plus 490 factures en plus », 320,00 € HT.',
  '« Formule propre » devient un tarif propre (Q8) : forfait, fonctions et plafond au prix écrit pour la société ; « au plus 480 factures en plus » (plus de 500 : sur devis).')
r(r'N24\.1-abonnement-baisse-a-venir', 'Page « Abonnement »', ABO + ' Baisse à venir de la formule ou des options.',
  CH_ABO + ' La baisse à venir devient « retrait à venir » d’une fonction (au 1er du mois suivant, ou à la fin de l’année payée), annulable ; si « Votre comptable » : la date de fin du lien.')
r(r'N24\.1-abonnement-(au-dela|nombre-de-factures-proche)', 'Page « Abonnement »', ABO + ' Bandeau du nombre de factures.', CH_ABO + ' Le bandeau des factures ne change pas.')
r(r'N24\.1-abonnement-vue-de-l-administrateur', 'Page « Abonnement »', ABO + ' Vue de l’administrateur, sans bouton.', CH_ABO + ' Phrase « Seul le propriétaire change la formule et les options. » à reformuler (Q1).')
r(r'N24\.1-abonnement-(a-l-annee|annee-qui-se-renouvelle)', 'Page « Abonnement »', ABO + ' Payé à l’année (Hôtel des Tilleuls, Complète, 70,55 € HT par mois, 846,60 € HT).',
  CH_ABO + ' Recalculer avec les 15 % sur le prix plafonné, les comptes au-delà de 1 et la caisse (à l’année moins 15 % : W27, QW27-1).')
r(r'N24\.1-abonnement-prix-annonce|E24\.6-a-faire-changement-de-prix|N24\.8-changement-de-prix', 'Changement de prix',
  'Annonce « Le prix de la formule Complète passe à 84,00 € HT par mois le 01/04/2028 » (prix fictif).',
  'Le changement de prix porte sur le forfait, une fonction, le plafond ou une option : reprendre l’exemple fictif sur le plafond (79 → 84 €, « Prix fictif »), à confirmer (Q9).')
r(r'N24\.1-abonnement-compte-sans-acces', 'Page « Abonnement »', 'Refus « Abonnement » pour un compte sans accès.', 'Aucun texte de formule : rien à changer.', 'aucun changement')
r(r'N24\.1-abonnement-', 'Page « Abonnement »', ABO, CH_ABO)

# ---------- Choix, changement ----------
r(r'N24\.10-changer-votre-formule-fenetre', 'Choisir ses fonctions',
  'Fenêtre : boutons Simple 13 / Essentielle 25 / Étendue 45 / Complète 79 et leurs descriptions, « Vos options » (établissements, comptes, factures « de 30 à 490 », « 500 ou plus, sur devis »), « Dès le 01/01/2028 : 235,00 € HT », double authentification.',
  'Redessiner : forfait 13 € + neuf fonctions cochables (dont « Stock », à la place de « Stock et fidélité », proposition v9 à confirmer) avec leur prix et ce qu’elles ajoutent, total en direct, plafond 79 €, « Charges » ajoutée d’elle-même, comptes (1 compris), établissements, factures (30 à 480, plus de 500 sur devis), caisses (W27), « Demander un devis ». Fonctions non prises : aucune formule proposée d’office.', 'modifier', ['C01','C02','C03','C04'])
r(r'N24\.10-changer-votre-formule-formule-propre', 'Choisir ses fonctions', 'Fenêtre d’une société à formule propre : « Les quatre formules », « au plus 490 factures en plus », « plus de 510 ».',
  'Fenêtre à tarif propre (Q8) : mêmes cases de fonctions à ses prix ; « au plus 480 », « plus de 500 ».')
r(r'N24\.10-changer-votre-formule-sous-la-complete', 'Retirer une fonction', 'Descendre sous la Complète : lien du cabinet qui finit, comptabilité en lecture seule, paiement par lien arrêté, CA3 déposée par vous.',
  'Devient la confirmation du retrait de fonctions (au mois suivant) : un bloc par fonction retirée (« Votre comptable » : « Le lien avec [cabinet] prendra fin le JJ/MM/AAAA. » ; « Comptabilité » : lecture seule ; « Paiement par lien » : liens déjà envoyés payables).', 'modifier', ['C06'])
r(r'N24\.10-changer-votre-formule-refus-poste-reconnu', 'Choisir ses fonctions', 'Refus de changer la formule depuis un poste reconnu.', 'Même refus, textes sans « formule » (Q1).')
r(r'N24\.10-prendre-plus-de-factures-a-l-annee', 'Choisir ses fonctions', 'Prendre plus de factures à l’année (Hôtel des Tilleuls, Complète, 805,80 € HT, hausse 7,27 €), « 500 ou plus ».',
  'Fenêtre aux fonctions à la place de la formule ; montants à recalculer ; « de 30 à 480 », « plus de 500 ».')
r(r'N24\.11-premieres-etapes-votre-formule', 'Premières étapes (inscription)',
  '« Ce qu’il vous faut » (neuf cases), quatre formules à bouton radio, paiement, factures, établissements 2 dont 1 compris, comptes 3 compris, « 99,00 € HT (118,80 € TTC) par mois ».',
  'Redessiner : le forfait choisi d’office, puis les neuf fonctions cochables avec prix (« Stock » remplace « Le stock bas et la fidélité ») (plus de formule ni de « Ce qu’il vous faut »), « Comptabilité » grisée au micro, plafond, 1 compte compris, caisses ; montant à recalculer.', 'modifier', ['C13','C04b'])
r(r'N24\.11-societe-invitee-par-son-cabinet', 'Premières étapes (inscription)', 'Premières étapes d’une société invitée : pas de choix de formule.', 'Rien à changer à l’image (le choix des fonctions se fait sur la page de l’invitation).', 'aucun changement')
r(r'N24\.13-(passer-a-l-annee|revenir-au-mois)', 'Page « Abonnement »', 'Fenêtres passer à l’année / revenir au mois : « la Complète, 79,00 € HT, avec 1 établissement, 3 comptes… », lignes « Formule Complète · avec… ».',
  CH_ABO + ' 15 % sur le prix plafonné et sur la caisse (W27, QW27-1).')
r(r'N24\.3-fenetre|N24\.3-regler-maintenant', 'Paiement de l’abonnement', 'Fenêtres de paiement posées sur la page « Abonnement » (formule, prix, « Changer votre formule et vos options » visibles derrière) ; montants des factures de PILIQI.',
  'Le fond suit la nouvelle page « Abonnement » ; montants à recalculer ; la fenêtre elle-même ne change pas.')
r(r'N24\.4-resilier', 'Résiliation', 'Résiliation : page « Abonnement » derrière la fenêtre (« Formule Complète »), textes « payé à l’année, fin de l’année payée ou plus tôt ».',
  'Fond à la carte ; à l’année, l’arrêt plus tôt reste permis (Q3) ; la fenêtre ne change pas sinon.')

# ---------- Invitation du cabinet et lien ----------
r(r'N13\.5-invitation-du-cabinet-votre-abonnement-commence-sans', 'Invitation d’un cabinet', 'Page d’après l’invitation sans la Complète : Étendue 45, 65,00 € HT, invitation « En attente », première facture 54,51 € HT.',
  'Devient « sans « Votre comptable » » : fonctions prises, invitation en attente jusqu’à « Votre comptable » ; montants à recalculer.')
r(r'N13\.5-invitation-du-cabinet-votre-abonnement-commence$', 'Invitation d’un cabinet', 'Page « Votre abonnement commence » : Complète 79 + Villeurbanne 20.',
  'Fonctions prises avec leur prix, plafond, caisses ; montants à recalculer.')
r(r'N13\.5-invitation-du-cabinet$', 'Invitation d’un cabinet', 'Page d’invitation : « Votre formule » (Complète d’office), « Ce qu’il vous faut », quatre formules, « l’invitation attend que vous preniez la Complète », 99,00 € HT, « 500 ou plus ».',
  'Choix des fonctions, « Votre comptable » cochée d’office (Q4), sans elle l’invitation attend ; « de 30 à 480 », « plus de 500 » ; montant à recalculer.', 'modifier', ['C14'])
r(r'N24\.14-a-faire-cabinet-attend', 'Invitation d’un cabinet', '« Cabinet Exemple attend votre lien : le lien avec un cabinet est dans la Complète. » Boutons « Changer votre formule… » / « Refuser ».',
  '« … est dans « Votre comptable ». » ; bouton « Ajouter « Votre comptable » ».')
r(r'N24\.14-changer-votre-formule-prendre', 'Invitation d’un cabinet', 'Fenêtre : Complète cochée, « 99,00 € HT au lieu de 65,00 € HT », « En enregistrant, vous prenez la Complète, et l’invitation… devient votre lien ».',
  'Fenêtre des fonctions avec « Votre comptable » cochée ; « En enregistrant, vous ajoutez « Votre comptable », et l’invitation devient votre lien » ; montants à recalculer.')
r(r'N24\.14-dossiers-invitation-en-attente', 'Invitation d’un cabinet', 'Dossiers du cabinet : « le lien avec votre cabinet est dans la formule Complète, que PILIQI lui propose d’office ».',
  '« … dans « Votre comptable », que PILIQI lui coche d’office ».')
r(r'N24\.14-mon-cabinet', 'Invitation d’un cabinet', '« Vous avez pris la Complète : l’invitation… est devenue votre lien » ; « à la prise de la Complète ».',
  '« Vous avez ajouté « Votre comptable » : … » ; « à l’ajout de « Votre comptable » ».')
r(r'N24\.14-refuser', 'Invitation d’un cabinet', '« son invitation attend que vous preniez la Complète… Votre formule et votre abonnement ne changent pas. »',
  '« … attend que vous ajoutiez « Votre comptable »… Votre abonnement ne change pas. »')
r(r'N24\.14-faire-apres-refus', 'Invitation d’un cabinet', '« À faire » après le refus, sans entrée de l’invitation.', 'Rien à changer.', 'aucun changement')

# ---------- Alertes, à faire ----------
r(r'N24\.12-a-faire-nombre', 'Factures comptées', '« Abonnement · 16 factures sur les 20 de votre forfait ce mois-ci. »', 'Texte gardé (le forfait existe).', 'aucun changement')
r(r'E24\.1-verification-validee-abonnement', 'Inscription : validation', 'Après la validation : « compte la formule Complète… 99,00 € HT ».',
  'Le forfait et les fonctions choisies aux premières étapes, le total et la caisse (N24.15 de W27) ; montant à recalculer.', 'modifier', ['C19'])
r(r'E24\.8-premieres-etapes-rien-n-est-facture', 'Premières étapes (inscription)', '« la Simple, 13,00 € HT par mois, est choisie d’office », bouton « Choisir votre formule » (version courante).',
  '« le forfait, 13,00 € HT par mois, est choisi d’office » ; bouton « Choisir vos fonctions ».')
r(r'E24\.5-creation-derniere-etape', 'Établissements', '« 20,00 € HT par mois… comme chaque établissement en plus de celui que comprend votre formule ».',
  '« … de celui que comprend votre forfait » ; avec la caisse proposée et son prix (W27).')
r(r'N24\.5-liste-etablissements-maison-ferrand-avec-nouvel|E24\.5-etablissements-compte-ce-mois|N24\.5-liste-etablissements-maison-ferrand-apres', 'Établissements',
  'Liste des établissements : « Compris dans votre formule · compté 31 jours ce mois » ou « celui que comprend votre formule ».', '« votre forfait » au lieu de « votre formule » ; puces de caisse (W27).')
r(r'E24\.5-(fermer|rouvrir)', 'Établissements', 'Fenêtres fermer / rouvrir : dernier jour compté, abonnement qui reprend.', 'Texte sans formule ; la caisse fermée ou rouverte avec l’établissement (W27).', 'modifier')
r(r'N24\.5-reactiver-fenetre', 'Résiliation', '« reprend aujourd’hui dans la formule Complète, avec 1 compte en plus et 20 factures ».',
  '« reprend aujourd’hui avec votre forfait et ces fonctions : … » ; montant à recalculer.')
r(r'N24\.5-reactiver-refus', 'Résiliation', 'Refus de réactiver (société effacée ou révoquée).', 'Rien à changer.', 'aucun changement')

# ---------- Factures de PILIQI ----------
r(r'N24\.6-facture-de-piliqi|N24\.6-facture-de-l-annee|N24\.6-facture-hausse|N24\.6-facture-factures-au-dela|N24\.6-avoir|N25\.16-(facture|avoir)-de-piliqi', 'Facture de PILIQI',
  'Facture ou avoir de PILIQI : lignes « Formule Complète · avec Mobile Express… », options ; facture de l’année « 12 mois × 79,00 € 948,00, −142,20 » ; montants.',
  'Lignes : forfait, une ligne par fonction à son prix, ligne « Plafond de 79 € » en déduction quand il joue (Q5), caisses par établissement, comptes au-delà de 1 ; hausse en cours de mois ou d’année au prorata (Q6) ; tous les montants à recalculer.')
r(r'N24\.2-factures-de-piliqi-avec', 'Facture de PILIQI', 'Liste des factures de PILIQI (montants, reste dû).', 'Montants à recalculer ; aucune formule nommée.')
r(r'N24\.2-factures-de-piliqi-vide', 'Facture de PILIQI', 'Liste vide des factures de PILIQI.', 'Rien à changer.', 'aucun changement')
r(r'N25\.16-(vue-du-mois|virement-recu)', 'Espace de l’éditeur', 'Vue du mois des abonnements : montants par société (308,12, 294,00, 103,20, 199,70 €).', 'Montants à recalculer ; aucune formule nommée dans les colonnes.')
r(r'E24\.7-|E24\.10-apres-votre-depart', 'Facture de PILIQI importée',
  'Facture de PILIQI reçue (308,12 € TTC) à attribuer, à importer en charge de toute la société, ou gardée après le départ.',
  'Montant à recalculer ; « Importer en charge » seulement avec la fonction « Charges ».')

# ---------- E-mails d'abonnement ----------
r(r'EM24\.11-', 'E-mails d’abonnement', '« Le prix de votre formule Complète change » ; 79 → 84 € HT ; abonnement 245 → 250 € HT.',
  '« Le prix [du forfait | de la fonction | du plafond] change » ; exemple fictif (Q9) ; montants à recalculer.')
r(r'EM24\.15-', 'E-mails d’abonnement', 'Objet et texte « formule ou options changées » ; « 150 factures au lieu de 200… 235,00 € HT ».',
  '« fonctions ou options changées » : fonctions ajoutées et retirées, date, nouveau total ; montants à recalculer.')
r(r'EM24\.1-', 'E-mails d’abonnement', 'E-mail de la facture de PILIQI : 308,12 € TTC, factures au-delà.', 'Montant à recalculer ; pas de formule nommée.')
r(r'EM24\.(2|3|4|5|6|7)-', 'E-mails d’abonnement', 'E-mails de paiement : refus, retard, rappels, mise en demeure, suspension, réactivation (montants des factures).', 'Montants à recalculer ; textes inchangés (la suspension laisse « clôturer vos caisses »).')
r(r'EM24\.16-', 'E-mails d’abonnement', 'Année qui se renouvelle : 846,60 € HT, 1 015,92 € TTC.', 'Montants à recalculer (plafond, comptes, caisse) ; ajouter la liste des fonctions (Q1).')
r(r'EM24\.13-|EM24\.14-', 'E-mails d’abonnement', 'Nombre de factures (80 %, première au-delà).', 'Rien à changer (forfait).', 'aucun changement')
r(r'EM24\.(8|9|10|12)-', 'E-mails d’abonnement', 'Carte qui expire, mandat, résiliation, rappel de plateforme, moyen de paiement changé : aucune formule ni montant de formule.', 'Rien à changer.', 'aucun changement')

# ---------- À faire / banderoles / suspensions ----------
r(r'E24\.6-a-faire|E24\.3-societe-resiliee|E24\.2-societe-suspendue|N24\.8-|F24\.1', 'Abonnement : à faire et états',
  '« À faire » ou état de l’espace : abonnement (moyen de paiement, plateforme, retard, suspension, résiliation, factures de PILIQI).',
  'Aucune formule nommée ; montants des factures à recalculer ; les blocs du tableau de bord suivent les fonctions prises (famille « Chiffres clés » et « TVA »).', 'aucun changement')
r(r'E24\.4-menu-societe-abonnement', 'Menus', 'Menu complet de l’espace de la société (toutes les fonctions).', 'Image gardée pour une société qui a tout ; ajouter le menu d’une société au forfait seul (C11).', 'aucun changement', ['C11'])
r(r'E24\.11-journal|E1\.1-journal|E25\.1-journal', 'Journal d’audit', 'Journal d’audit : lignes d’abonnement (résiliation, moyen de paiement, réactivation).', 'Aucune ligne de formule ; rien à changer (les lignes « fonction ajoutée / retirée » viennent avec les gestes).', 'aucun changement')

# ---------- Conditions générales ----------
r(r'E24\.9-conditions-generales-abonnement|N24\.9-apercu-pdf-version-conditions-generales', 'Conditions générales',
  '§ 1 les quatre formules (13/25/45/79) et options, § 2 année, § 3 jours comptés, § 8 « chaque formule… garde le prix ».',
  'Réécrire : forfait, neuf fonctions et leurs prix, plafond, « Charges » ajoutée d’elle-même, caisse en option, comptes (1 compris), factures, ajout tout de suite / retrait au mois suivant, prix gardés 12 mois ; nouvelle version présentée au propriétaire.')
r(r'E24\.9-conditions-changent-prix|N24\.9-apercu-pdf-conditions-generales-version|N24\.9-apercu-pdf-version-acceptee', 'Conditions générales',
  'Conditions avec le bandeau « La formule Complète passe à 84,00 € ».', 'Bandeau sur l’élément qui change (Q9) et texte à la carte.')
r(r'N24\.9-(enregistrement|moyen|paiement-en-cours|rien)', 'Paiement de l’abonnement', 'Retour du prestataire d’encaissement.', 'Rien à changer (montant 270,00 € d’une facture déjà émise, à aligner sur l’exemple).', 'aucun changement')
r(r'N24-confirmation-verifie-apres-appel', 'Abonnement : à faire et états', 'Alerte « Votre société sera suspendue… ».', 'Rien à changer.', 'aucun changement')
r(r'N5\.9-|N9\.8-', 'Chiffres clés (famille)', 'Tableau de bord de la société (chiffres, TVA) rangé dans le dossier des abonnements.', 'Rien sur la formule ; voir la famille « Chiffres clés » et « TVA ».', 'aucun changement')

# ---------- Comptabilité, micro, caisse ----------
r(r'N11\.1-tenue-sortie-du-micro', 'Comptabilité (formule nommée)', '« … la loi lui demande une comptabilité, que PILIQI tient dans la Complète. » + « Changer votre formule et vos options » (version courante).',
  '« … que PILIQI tient avec la fonction « Comptabilité ». » ; bouton « Ajouter « Comptabilité » » (avec « Charges »).')
r(r'N11\.15-a-faire-passage-au-reel', 'Comptabilité (formule nommée)', '« la Complète la tient avec votre comptable. Choisissez la formule qui vous convient. »',
  '« PILIQI la tient avec la fonction « Comptabilité » ; « Votre comptable » pour la tenir avec lui. » ; bouton « Choisir vos fonctions ».')
r(r'N6\.11-ecran-page-retiree-sp16|SP16-', 'Paiement par lien (formule nommée)', '« Paiement en ligne » « demande la formule Complète ».', '« demande la fonction « Paiement par lien » ».')
r(r'N1\.[13]-', 'Établissements', '« … et l’établissement compris dans votre formule ne changent pas. »', '« … compris dans votre forfait … ».')
r(r'E3\.5-menu-de-la-societe-version-des-regles', 'Comptes comptés', '« 2 comptes en plus du vôtre ».', 'Recompter avec 1 compte compris (Q2).')

# ---------- Espace de l'éditeur ----------
r(r'N25\.4-fiche-societe-validee-abonnement', 'Espace de l’éditeur', 'Fiche : « Formule Complète · chaque mois ».', '« Forfait + [fonctions] · chaque mois », plafond, caisses.')
r(r'N25\.4-fiche-societe', 'Espace de l’éditeur', 'Fiche d’une société : onglet « Abonnement » non ouvert, ou abonnement résilié, sans formule nommée.', 'Rien à changer.', 'aucun changement')
r(r'N25\.21-', 'Espace de l’éditeur', '« Écrire une formule propre » (formule de base Étendue, « au plus 490 factures en plus », « plus de 510 »), fiche avec ou sans formule propre, geste à deux opérateurs.',
  '« Écrire un tarif propre » (Q8) : prix propres du forfait, des fonctions, du plafond ; factures « au plus 480 », « plus de 500 ».')
r(r'N25\.18-', 'Espace de l’éditeur', 'Statistiques (factures et tickets par jour et territoire) : aucune statistique par formule.', 'Rien à changer pour la carte (W27 y ajoute les caisses).', 'aucun changement')

# ---------- Suspensions et départ (aucune formule) ----------
r(r'E25\.|EM25\.9|N21\.|C21b\.4|S2-societe-resiliee', 'Abonnement : à faire et états', 'Mention générique de l’abonnement (suspension, résiliation, départ, actes de l’éditeur) ; aucune formule.', 'Rien à changer (montants de factures de PILIQI à recalculer s’il y en a).', 'aucun changement')

# ---------- Site public ----------
r(r'SP8-abonnements', 'Page publique « Abonnements »', 'Toute la page : quatre formules (cartes, « Ce qu’il vous faut », calculateur, tableau ligne par ligne), comptes compris 1/2/3/3, « Un pas à chaque formule », cabinets « vous choisissez votre formule », « 500 factures ou plus », image « Abonnement ».',
  'Refaire la page à la carte (page v8 de l’éditeur) : forfait, neuf fonctions (la case « Stock » avec ses lignes, la remise de fidélité dans le forfait, proposition v9 à confirmer ; forfait : « Acheter » au lieu de « Acheter et stocker », « Garder » complété, « Chaque établissement chez lui : ses ventes, ses achats, sa numérotation », lignes de caisse ôtées), plafond, caisse en option (pas « Autant de caisses que vous voulez » dans le forfait), comptes, factures (plus de 500 sur devis), à l’année, « Ce qui compte » (ôter « et la facture d’acompte » : les acomptes ne comptent pas, décision du 19/12), cabinets : lien vers leur page (W28) ; calculateur réécrit ; image refaite.')
r(r'SP1-accueil', 'Site public', '« Quatre formules : 13 €, 25 €, 45 € ou 79 € HT… », « L’abonnement compte votre formule et vos options », image « Abonnement ».', '« Un forfait à 13 € HT par mois, et les fonctions que vous ajoutez, jamais plus de 79 € HT… » ; « votre forfait, vos fonctions et vos options » ; image refaite (W27 : la caisse n’est plus comprise) ; « achats et stock », « Encaisser : la caisse » : dire que le stock (case « Stock », proposition v9 à confirmer) et la caisse s’ajoutent au forfait.')
r(r'SP2-ce-que-fait', 'Site public', 'Paiement par lien « dans la formule Complète » ; TVA en temps réel, charges, « Trésorerie », comptabilité et comptable présentés sans dire qu’ils s’ajoutent ; « Tout établissement a sa caisse sécurisée ».', '« avec la fonction « Paiement par lien » » ; dire que ces fonctions s’ajoutent au forfait (lien vers « Abonnements ») ; la caisse en option à 20 € (W27) ; « Le stock naît des achats » : « avec la fonction « Stock » » (proposition v9 à confirmer).')
r(r'SP13-', 'Site public', 'Page « Avec votre comptable » : comptabilité, charges validées, CA3 déposée par le cabinet ; aucune formule nommée.', 'Ajouter « avec la fonction « Votre comptable » » ; charges validées avec « Charges », écritures avec « Comptabilité » (lien vers « Abonnements »).')
r(r'SP10-', 'Site public', '« L’abonnement compte vos établissements… » (et la caisse sécurisée).', '« L’abonnement compte votre forfait, vos fonctions, vos établissements, vos comptes et vos factures » ; caisse (W27).')
r(r'SP4-caisse', 'Site public : caisse', '« Tout établissement a sa caisse sécurisée, avec ses clôtures et son ticket Z » : la caisse présentée comme comprise.', '« Tout établissement a son registre sécurisé… même sans caisse au comptoir » ; la caisse en option à 20 € HT (dessin prévu par W27).')
r(r'SP5-pour', 'Site public : caisse', 'Restauration, hébergement : la caisse présentée comme comprise.', '« avec l’option Caisse de l’établissement » ; « un hôtel qui ne vend qu’en facture n’a pas besoin de la caisse » (dessin prévu par W27).')
r(r'SP7-', 'Site public : caisse', '« …avec les archives signées de chaque caisse ».', '« …de chaque établissement » (W27).')
r(r'SP3-|SP15-|SP6-cabinets', 'Site public', 'Page publique sans formule nommée (facture électronique, aide, cabinets).', 'Rien à changer pour la carte ; SP6 : lien vers la page d’abonnement des cabinets (W28).', 'aucun changement')
r(r'SP9-commencer', 'Site public', '« Vous reprenez ce que les règles tiennent » : stock repris par l’inventaire d’ouverture, crédit de TVA, bilan d’ouverture, présentés comme compris.', 'Dire la fonction de chacun : stock avec « Stock » (proposition v9 à confirmer), crédit de TVA avec « TVA en temps réel », bilan d’ouverture avec « Comptabilité » (lien vers « Abonnements ») ; le livre de police reste (Q17).')
r(r'SP11-|SP12-|SP14-', 'Site public', 'Page publique sans formule ni prix (inscription, démonstration, état du service, aide).', 'Rien à changer pour la carte (SP11 : entrée « sans caisse » de W27).', 'aucun changement')
r(r'N11-conditions-generales|N10-politique|N2b-apercu', 'Conditions générales', 'Page des conditions ou de confidentialité : pas de texte de formule dans l’image.', 'Rien à changer à l’image ; le texte de la partie « Abonnement » est réécrit avec E24.9 et N24.9.', 'aucun changement')
r(r'N22\.1-', 'Site public', 'API et webhooks.', 'Rien à changer.', 'aucun changement')

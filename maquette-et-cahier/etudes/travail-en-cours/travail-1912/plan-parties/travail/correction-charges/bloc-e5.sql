-- E5 charge née validée par le cabinet lié (lien 1 : établissement 1 et « Toute la société ») : contexte de
--    l'espace du cabinet, verrou du lien par le compte 4 (collaborateur comptable de l'équipe du dossier),
--    puis contexte du client posé dans la transaction par set_config(…, true), remis à la fin de la transaction
SELECT set_config('piliqi.societe_id', '3', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
BEGIN;
SELECT etablissements AS lien_etabs FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l1')::uuid, 4, 'charges',
  (SELECT uuid FROM etablissements WHERE id = 1), 'valider') \gset
SELECT set_config('piliqi.societe_id', '1', true), set_config('piliqi.etablissement_id', '', true),
       set_config('piliqi.etablissements_lisibles', :'lien_etabs', true), set_config('piliqi.etablissements_ecriture', :'lien_etabs', true) \gset
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, numero_piece, date_piece, mois_tva,
  total_ht, total_tva, total_ttc, total_tva_deductible, deposee_par_cabinet_id, deposee_cabinet_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 1, 'a_valider', 'comptable', 'honoraires', 'Avocat', 'H-5', '2027-03-10', '2027-03-01', 50000, 10000, 60000, 10000, 4, 3, 1, 'Collaborateur C', now(), now());
SELECT set_config('essai.c4', id::text, false) FROM charges WHERE numero_piece = 'H-5' \gset
INSERT INTO lignes_de_charge (societe_id, charge_id, rang, nature, taux, ht, tva, ttc, pourcentage_nature, tva_deductible, created_at, updated_at)
  VALUES (1, current_setting('essai.c4')::bigint, 1, 'toute_la_tva', 2000, 50000, 10000, 60000, 100, 10000, now(), now());
INSERT INTO pieces_de_charge (societe_id, charge_id, ordre, envoi, nom, type_mime, taille, compte_dans_la_place, empreinte, chemin_original,
  analysee_le, recu_le, ajoutee_par_cabinet_id, ajoutee_cabinet_id, ajoutee_lien_id, ajoutee_par_nom, created_at, updated_at)
  VALUES (1, current_setting('essai.c4')::bigint, 1, uuidv7(), 'honoraires.pdf', 'application/pdf', 1500, false, repeat('d', 64), 'societe-1/ddd.pdf',
  now(), now(), 4, 3, 1, 'Collaborateur C', now(), now());
UPDATE charges SET etat = 'validee', validee_par = 'cabinet', validee_par_cabinet_id = 4, validee_cabinet_id = 3, validee_lien_id = 1,
  validee_par_nom = 'Collaborateur C', validee_le = now(), mois_tva_fixe = true, updated_at = now() WHERE id = current_setting('essai.c4')::bigint;
COMMIT;
DO $$ BEGIN
  IF current_setting('piliqi.societe_id') <> '3' OR current_setting('piliqi.etablissements_ecriture') <> '' THEN
    RAISE EXCEPTION 'ÉCHEC E5b : le contexte du client reste après la transaction du geste';
  END IF;
  RAISE NOTICE 'OK E5 : charge née validée par le cabinet lié, après le verrou du lien, le contexte du client remis à la fin';
END $$;

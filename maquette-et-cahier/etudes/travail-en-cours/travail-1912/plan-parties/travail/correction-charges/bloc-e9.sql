-- E9 l'expert-comptable déclaré (compte 5 de la société A) : contexte de l'espace de la société, établissements
--    de sa déclaration lisibles, aucun où écrire ; sans le verrou, l'établissement 2 lui est refusé ; après le
--    verrou de sa déclaration, le contexte d'écriture se pose dans la transaction et se remet à sa fin
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN
    INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
      deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
      VALUES (1, 2, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Huissier', '2027-04-03', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC R29 : l''expert-comptable déclaré écrit sans le contexte posé après le verrou'; END IF;
  RAISE NOTICE 'OK R29 : %', refus;
END $$;
BEGIN;
SELECT etablissements AS lien_etabs FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'saisir') \gset
SELECT set_config('piliqi.etablissements_ecriture', :'lien_etabs', true) \gset
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
  deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, NULL, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Commissaire aux comptes', '2027-04-02', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
INSERT INTO charges (societe_id, etablissement_id, etat, origine, type, fournisseur, date_piece, mois_tva,
  deposee_par_id, deposee_lien_id, deposee_par_nom, created_at, updated_at)
  VALUES (1, 2, 'piece_sans_chiffres', 'comptable', 'honoraires', 'Huissier', '2027-04-03', '2027-04-01', 5, 2, 'Expert déclaré de A', now(), now());
COMMIT;
DO $$ BEGIN
  IF current_setting('piliqi.etablissements_ecriture') <> '' THEN
    RAISE EXCEPTION 'ÉCHEC E9b : le contexte d''écriture reste après la transaction du geste';
  END IF;
  RAISE NOTICE 'OK E9 : l''expert-comptable déclaré dépose par sa déclaration en cours, après son verrou ; contexte remis à la fin';
END $$;
-- la suite des essais reprend l'espace de la société A (propriétaire)
SELECT set_config('piliqi.societe_id', '1', false), set_config('piliqi.etablissement_id', '', false),
       set_config('piliqi.etablissements_lisibles', '1,2', false), set_config('piliqi.etablissements_ecriture', '1,2', false) \gset

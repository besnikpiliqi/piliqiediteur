
-- V : le verrou du lien refuse chaque cas, et chaque rôle n'a que ses gestes (contexte de l'espace du cabinet C)
DO $$ DECLARE r record; refus text; BEGIN
  FOR r IN SELECT * FROM (VALUES
      ('V1', 1, 4, NULL::bigint, 'valider', true),    -- collaborateur comptable : valide
      ('V2', 1, 6, NULL, 'valider', false),           -- assistant : ne valide pas
      ('V3', 1, 6, NULL, 'saisir', true),             -- assistant : saisit
      ('V4', 1, 7, NULL, 'saisir', false),            -- consultation : ne saisit pas
      ('V5', 1, 7, NULL, 'lire', true),               -- consultation : lit
      ('V6', 1, 8, NULL, 'lire', true),               -- propriétaire du cabinet : lit
      ('V7', 1, 8, NULL, 'saisir', false),            -- propriétaire du cabinet : ne saisit pas
      ('V8', 1, 9, NULL, 'lire', false),              -- compte hors de l'équipe du dossier
      ('V9', 3, 4, NULL, 'lire', false),              -- lien fini
      ('V10', 1, 4, 2, 'saisir', false),              -- établissement que le lien n'ouvre pas
      ('V11', 1, 4, 1, 'saisir', true),               -- établissement que le lien ouvre
      ('V12', 7, 4, NULL, 'lire', false),             -- case « Charges » non accordée
      ('V13', 1, 3, NULL, 'lire', false),             -- compte d'une autre société
      ('V14', 2, 4, NULL, 'lire', false),             -- déclaration d'une autre société : introuvable depuis le cabinet
      ('V15', 1, 4, NULL, 'supprimer', false)         -- geste inconnu
    ) AS t(code, lien, compte, etab, geste, permis)
  LOOP
    refus := NULL;
    BEGIN
      PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l' || r.lien)::uuid, r.compte, 'charges',
        (SELECT e.uuid FROM etablissements e WHERE e.id = r.etab), r.geste);
    EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
    IF r.permis AND refus IS NOT NULL THEN RAISE EXCEPTION 'ÉCHEC % : geste permis refusé : %', r.code, refus; END IF;
    IF NOT r.permis AND refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC % : geste refusé accepté', r.code; END IF;
    RAISE NOTICE 'OK % : %', r.code, coalesce(refus, 'permis');
  END LOOP;
END $$;
-- cabinet non vérifié (D) ; déclaration de l'expert-comptable de A, depuis l'espace de A ; autre société
SELECT set_config('piliqi.societe_id', '4', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l5')::uuid, 10, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V16 : cabinet non vérifié accepté'; END IF;
  RAISE NOTICE 'OK V16 : %', refus;
END $$;
SELECT set_config('piliqi.societe_id', '1', false) \gset
DO $$ DECLARE refus text; n text; BEGIN
  SELECT etablissements INTO n FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'valider');
  IF n IS DISTINCT FROM '1,2' THEN RAISE EXCEPTION 'ÉCHEC V17 : établissements de la déclaration % (1,2 attendus)', n; END IF;
  RAISE NOTICE 'OK V17 : l''expert-comptable déclaré valide, établissements de sa déclaration %', n;
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 2, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V18 : un compte de la société hors de la déclaration accepté'; END IF;
  RAISE NOTICE 'OK V18 : %', refus;
  refus := NULL;
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l1')::uuid, 4, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V19 : le lien du cabinet verrouillé depuis la société cliente'; END IF;
  RAISE NOTICE 'OK V19 : %', refus;
END $$;
-- un lien de A n'est pas visible dans la portée de B
SELECT set_config('piliqi.societe_id', '2', false) \gset
DO $$ DECLARE refus text; BEGIN
  BEGIN PERFORM 1 FROM public.verrouiller_lien_du_cabinet(current_setting('essai.l2')::uuid, 5, 'charges', NULL, 'lire');
  EXCEPTION WHEN OTHERS THEN refus := SQLERRM; END;
  IF refus IS NULL THEN RAISE EXCEPTION 'ÉCHEC V20 : déclaration de A verrouillée depuis B'; END IF;
  RAISE NOTICE 'OK V20 : %', refus;
END $$;

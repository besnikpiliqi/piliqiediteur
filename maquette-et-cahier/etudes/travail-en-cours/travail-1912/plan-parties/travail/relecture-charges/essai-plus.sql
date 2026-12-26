\pset format unaligned
\pset tuples_only on
\pset fieldsep '|'
SELECT 'COL', table_name, column_name FROM information_schema.columns WHERE table_schema = 'public' AND table_name IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe') ORDER BY 2, ordinal_position;
SELECT 'CON', conrelid::regclass::text, conname FROM pg_constraint WHERE conrelid::regclass::text IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe') ORDER BY 2, 3;
SELECT 'IDX', tablename, indexname FROM pg_indexes WHERE schemaname = 'public' AND tablename IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe') ORDER BY 2, 3;
SELECT 'TRG', tgrelid::regclass::text, tgname FROM pg_trigger WHERE NOT tgisinternal AND tgrelid::regclass::text IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe') ORDER BY 2, 3;
SELECT 'POL', tablename, policyname FROM pg_policies WHERE tablename IN ('charges','lignes_de_charge','pieces_de_charge','fichiers_en_controle_societe','types_de_charge_de_la_societe','liens_cabinet') ORDER BY 2, 3;
SELECT 'FN', p.proname, p.provolatile FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'public' ORDER BY 2;
\pset tuples_only off
CREATE FUNCTION public.essai_verrou_stable(p bigint) RETURNS boolean LANGUAGE sql STABLE AS $$ SELECT EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.id = p FOR SHARE) $$;
SELECT 'stable' AS essai, public.essai_verrou_stable(1);
CREATE FUNCTION public.essai_verrou_volatile(p bigint) RETURNS boolean LANGUAGE sql VOLATILE AS $$ SELECT EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.id = p FOR SHARE) $$;
SELECT 'volatile' AS essai, public.essai_verrou_volatile(1);

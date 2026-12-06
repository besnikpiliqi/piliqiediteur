<?php

namespace Tests\Feature\Tenancy;

use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

/**
 * En base, une ligne d'un magasin qui désigne une fiche de sa société (un
 * fournisseur, un type de charge, le lien d'un cabinet) ne désigne jamais
 * celle d'une autre société, et une fiche de société qui désigne un
 * magasin (le magasin de sa création ou de sa dernière écriture) ne désigne
 * jamais celui d'une autre société : toute référence passe par une clé
 * composée (societe_id, colonne) → (societe_id, id). Les références entre
 * deux tables d'un magasin sont éprouvées par
 * ReferencesEntreMagasinsEnBaseTest.
 *
 * La liste des références se lit dans le catalogue de PostgreSQL, jamais
 * dans une liste écrite ici : une table ou une référence ajoutée plus tard
 * y entre d'elle-même.
 */
class ReferencesVersLaSocieteEnBaseTest extends TestCase
{
    use RefreshDatabase;

    /**
     * Chaque clé étrangère de la table d'un magasin (qui a magasin_id)
     * vers une table de société (qui a societe_id et pas magasin_id), hors
     * les comptes, les magasins et les sociétés elles-mêmes : nom de la
     * contrainte, table, colonnes, table visée et ses colonnes.
     *
     * @return list<array{nom: string, table: string, colonnes: list<string>, cible: string, colonnes_cibles: list<string>}>
     */
    private function referencesDUnMagasinVersLaSociete(): array
    {
        return $this->references(<<<'SQL'
            and exists (select 1 from pg_attribute a where a.attrelid = c.conrelid and a.attname = 'magasin_id' and not a.attisdropped)
            and exists (select 1 from pg_attribute a where a.attrelid = c.confrelid and a.attname = 'societe_id' and not a.attisdropped)
            and not exists (select 1 from pg_attribute a where a.attrelid = c.confrelid and a.attname = 'magasin_id' and not a.attisdropped)
            and t.relname not in ('users', 'magasins', 'societes')
            SQL);
    }

    /**
     * Chaque clé étrangère d'une table de société (qui a societe_id et pas
     * magasin_id) vers les magasins.
     *
     * @return list<array{nom: string, table: string, colonnes: list<string>, cible: string, colonnes_cibles: list<string>}>
     */
    private function referencesDUneSocieteVersUnMagasin(): array
    {
        return $this->references(<<<'SQL'
            and exists (select 1 from pg_attribute a where a.attrelid = c.conrelid and a.attname = 'societe_id' and not a.attisdropped)
            and not exists (select 1 from pg_attribute a where a.attrelid = c.conrelid and a.attname = 'magasin_id' and not a.attisdropped)
            and t.relname = 'magasins'
            SQL);
    }

    /**
     * @param  string  $conditions  les conditions de la requête, à la suite de celles des clés étrangères du schéma public
     * @return list<array{nom: string, table: string, colonnes: list<string>, cible: string, colonnes_cibles: list<string>}>
     */
    private function references(string $conditions): array
    {
        $references = DB::select(<<<SQL
            select c.conname as nom,
                   s.relname as table_source,
                   t.relname as table_cible,
                   (select string_agg(a.attname, ',' order by k.ordre) from unnest(c.conkey) with ordinality k(numero, ordre)
                      join pg_attribute a on a.attrelid = c.conrelid and a.attnum = k.numero) as colonnes,
                   (select string_agg(a.attname, ',' order by k.ordre) from unnest(c.confkey) with ordinality k(numero, ordre)
                      join pg_attribute a on a.attrelid = c.confrelid and a.attnum = k.numero) as colonnes_cibles
              from pg_constraint c
              join pg_class s on s.oid = c.conrelid
              join pg_class t on t.oid = c.confrelid
             where c.contype = 'f'
               and c.connamespace = 'public'::regnamespace
               {$conditions}
             order by s.relname, c.conname
            SQL);

        return array_map(static fn (object $reference): array => [
            'nom' => (string) $reference->nom,
            'table' => (string) $reference->table_source,
            'colonnes' => explode(',', (string) $reference->colonnes),
            'cible' => (string) $reference->table_cible,
            'colonnes_cibles' => explode(',', (string) $reference->colonnes_cibles),
        ], $references);
    }

    /**
     * @param  list<array{nom: string, table: string, colonnes: list<string>, cible: string, colonnes_cibles: list<string>}>  $references
     * @return list<string>
     */
    private static function nonComposees(array $references): array
    {
        $nonComposees = [];

        foreach ($references as $reference) {
            $composee = count($reference['colonnes']) === 2
                && $reference['colonnes'][0] === 'societe_id'
                && $reference['colonnes_cibles'] === ['societe_id', 'id'];

            if (! $composee) {
                $nonComposees[] = "{$reference['table']} ({$reference['nom']}) → {$reference['cible']}";
            }
        }

        return $nonComposees;
    }

    public function test_toute_reference_d_une_table_d_un_magasin_vers_une_fiche_de_societe_est_une_cle_composee(): void
    {
        $references = $this->referencesDUnMagasinVersLaSociete();
        $designees = array_map(static fn (array $reference): string => "{$reference['table']}.{$reference['colonnes'][1]} → {$reference['cible']}", $references);

        $this->assertGreaterThanOrEqual(4, count($references), 'Le catalogue doit décrire toutes les références d\'un magasin vers une fiche de sa société.');
        $this->assertContains('produits.fournisseur_id → fournisseurs', $designees);
        $this->assertContains('factures_achat.fournisseur_id → fournisseurs', $designees);
        $this->assertContains('charges.type_de_la_societe_id → types_de_charge_de_la_societe', $designees);
        $this->assertSame([], self::nonComposees($references), 'Ces références ne gardent pas la fiche visée dans la même société.');
    }

    public function test_toute_reference_d_une_fiche_de_societe_vers_un_magasin_est_une_cle_composee(): void
    {
        $references = $this->referencesDUneSocieteVersUnMagasin();
        $designees = array_map(static fn (array $reference): string => "{$reference['table']}.{$reference['colonnes'][1]}", $references);

        $this->assertGreaterThanOrEqual(2, count($references), 'Le catalogue doit décrire les magasins d\'écriture des fiches de la société.');
        $this->assertContains('fournisseurs.cree_dans_magasin_id', $designees);
        $this->assertContains('fournisseurs.modifie_dans_magasin_id', $designees);
        $this->assertSame([], self::nonComposees($references), 'Ces références ne gardent pas le magasin visé dans la même société.');
    }

    /**
     * Les clés composées vers un fournisseur ne tiennent que si la table
     * porte l'unicité (societe_id, id) qu'elles visent ; son SIRET est
     * unique dans la société (index unique composé), et la fiche ne porte
     * ni magasin_id ni référence nulle vers ses magasins d'écriture.
     */
    public function test_la_table_des_fournisseurs_est_de_la_societe_et_retient_ses_magasins_d_ecriture(): void
    {
        $uniques = array_map(static fn (object $index): string => (string) $index->colonnes, DB::select(<<<'SQL'
            select (select string_agg(a.attname, ',' order by k.ordre) from unnest(i.indkey::int2[]) with ordinality k(numero, ordre)
                      join pg_attribute a on a.attrelid = i.indrelid and a.attnum = k.numero) as colonnes
              from pg_index i
             where i.indrelid = 'fournisseurs'::regclass and i.indisunique
            SQL));
        $colonnes = DB::select(<<<'SQL'
            select column_name as nom, is_nullable as nullable
              from information_schema.columns
             where table_schema = 'public' and table_name = 'fournisseurs'
            SQL);
        $nullables = [];

        foreach ($colonnes as $colonne) {
            $nullables[(string) $colonne->nom] = $colonne->nullable === 'YES';
        }

        $this->assertContains('societe_id,id', $uniques);
        $this->assertContains('societe_id,siret', $uniques);
        $this->assertArrayNotHasKey('magasin_id', $nullables);
        $this->assertArrayHasKey('societe_id', $nullables);
        $this->assertFalse($nullables['societe_id']);
        $this->assertTrue($nullables['cree_dans_magasin_id'], 'Nul veut dire « l\'espace de la société ».');
        $this->assertTrue($nullables['modifie_dans_magasin_id'], 'Nul veut dire « l\'espace de la société ».');
    }
}

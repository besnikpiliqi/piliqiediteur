<?php

namespace App\Domain\Achats\Support;

use App\Domain\CaisseSecurisee\Support\DeclencheursDeProtection;
use App\Domain\Tenancy\Support\LitteralSql;
use Illuminate\Support\Facades\DB;

/**
 * La garde par laquelle la base elle-même tient l'identité du fournisseur
 * figée sur une facture d'achat (voir FactureAchat::figerLeFournisseur()),
 * même écrite par DB::table(), une requête brute ou une action
 * défectueuse :
 * - un brouillon n'en a aucune : il lit la fiche du fournisseur ;
 * - à la validation, comme à l'insertion d'un achat déjà validé ou au
 *   changement de fournisseur d'un achat validé (voir
 *   ModifierFactureAchatAction), elle est la copie exacte de la fiche du
 *   fournisseur de l'achat, dans sa société : nom, SIRET, n° de TVA,
 *   adresse, complément, code postal, ville et pays ;
 * - ensuite, tant que l'achat garde son fournisseur, elle ne change plus,
 *   quoi que devienne la fiche, commune aux magasins de la société.
 * La fiche se lit sous un verrou partagé, pris avant de la comparer : sa
 * modification simultanée (voir ModifierUneFicheAction), qui la verrouille,
 * passe tout entière avant la copie, qui la voit, ou après elle ; la copie
 * n'en mêle jamais deux versions. Les actions la verrouillent déjà de même
 * (voir ValiderFactureAchatAction).
 *
 * Une fonction plpgsql, appelée par un déclencheur BEFORE INSERT et BEFORE
 * UPDATE du statut, du fournisseur ou d'une colonne de la copie : les
 * autres écritures d'un achat (ses totaux, sa marque « pièce du
 * fournisseur manquante ») ne la réveillent pas. La contrainte
 * factures_achat_identite_du_fournisseur de sa table (voir la migration
 * create_factures_achat_table) tient de plus, même déclencheurs levés,
 * qu'un brouillon n'en a aucune et qu'un achat validé a le nom et le pays
 * de son fournisseur.
 */
final class GardesDeLIdentiteDuFournisseur
{
    public const GARDE = 'factures_achat_fournisseur_fige';

    private const TABLE = 'factures_achat';

    private const REFUS = 'l\'identité du fournisseur d\'une facture d\'achat est la copie de sa fiche prise à sa validation, et ne change plus ensuite ; un brouillon n\'en a aucune';

    /**
     * Les colonnes de la copie, dans l'ordre des colonnes de la fiche
     * qu'elles copient (voir FICHE).
     */
    private const COPIE = 'fournisseur_nom, fournisseur_siret, fournisseur_numero_tva, fournisseur_adresse, fournisseur_complement_adresse, fournisseur_code_postal, fournisseur_ville, fournisseur_pays';

    private const COPIE_NOUVELLE = 'NEW.fournisseur_nom, NEW.fournisseur_siret, NEW.fournisseur_numero_tva, NEW.fournisseur_adresse, NEW.fournisseur_complement_adresse, NEW.fournisseur_code_postal, NEW.fournisseur_ville, NEW.fournisseur_pays';

    private const COPIE_ANCIENNE = 'OLD.fournisseur_nom, OLD.fournisseur_siret, OLD.fournisseur_numero_tva, OLD.fournisseur_adresse, OLD.fournisseur_complement_adresse, OLD.fournisseur_code_postal, OLD.fournisseur_ville, OLD.fournisseur_pays';

    private const FICHE = 'fiche.nom, fiche.siret, fiche.numero_tva, fiche.adresse, fiche.complement_adresse, fiche.code_postal, fiche.ville, fiche.pays';

    public static function poser(): void
    {
        $connexion = DB::connection();
        $refus = "RAISE EXCEPTION '%', ".LitteralSql::de(self::GARDE.' : '.self::REFUS).';';

        $connexion->unprepared('CREATE OR REPLACE FUNCTION garde_'.self::GARDE.'() RETURNS trigger LANGUAGE plpgsql '.DeclencheursDeProtection::CHEMIN_DE_RECHERCHE.' AS $$ BEGIN '
            ."IF NEW.statut <> 'validee' THEN "
            .'IF NOT (('.self::COPIE_NOUVELLE.') IS NULL) THEN '.$refus.' END IF; '
            .'RETURN NEW; '
            .'END IF; '
            ."IF TG_OP = 'UPDATE' AND OLD.statut = 'validee' AND NEW.fournisseur_id IS NOT DISTINCT FROM OLD.fournisseur_id THEN "
            .'IF ('.self::COPIE_NOUVELLE.') IS DISTINCT FROM ('.self::COPIE_ANCIENNE.') THEN '.$refus.' END IF; '
            .'RETURN NEW; '
            .'END IF; '
            .'PERFORM 1 FROM fournisseurs WHERE societe_id = NEW.societe_id AND id = NEW.fournisseur_id FOR SHARE; '
            .'IF NOT EXISTS (SELECT 1 FROM fournisseurs AS fiche WHERE fiche.societe_id = NEW.societe_id AND fiche.id = NEW.fournisseur_id AND ('.self::FICHE.') IS NOT DISTINCT FROM ('.self::COPIE_NOUVELLE.')) THEN '.$refus.' END IF; '
            .'RETURN NEW; END $$');
        $connexion->unprepared('CREATE TRIGGER '.self::GARDE.' BEFORE INSERT OR UPDATE OF statut, fournisseur_id, '.self::COPIE.' ON '.self::TABLE.' FOR EACH ROW EXECUTE FUNCTION garde_'.self::GARDE.'()');
    }

    /**
     * Retire le déclencheur, puis sa fonction.
     */
    public static function retirer(): void
    {
        $connexion = DB::connection();

        $connexion->unprepared('DROP TRIGGER IF EXISTS '.self::GARDE.' ON '.self::TABLE);
        $connexion->unprepared('DROP FUNCTION IF EXISTS garde_'.self::GARDE.'()');
    }
}

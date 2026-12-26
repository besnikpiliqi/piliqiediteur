<?php

use App\Domain\Cabinets\Support\GardesDesCabinets;
use App\Domain\CaisseSecurisee\Support\DeclencheursDeProtection;
use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('fournisseurs', function (Blueprint $table) {
            $table->id();
            // Un fournisseur facture la société, qui fait livrer l'achat à
            // l'un de ses magasins : il appartient à la société, jamais à
            // un magasin, et se propose dans chacun d'eux (voir
            // Fournisseur). Sa société ne change jamais (voir plus bas).
            $table->foreignId('societe_id')->constrained('societes')->restrictOnDelete();
            $table->string('nom', 150);
            // SIRET (établissement précis), pas SIREN : unique dans la
            // société, archivés compris (voir FournisseurResource).
            $table->string('siret', 14)->nullable();
            $table->string('numero_tva', 20)->nullable();
            $table->string('adresse')->nullable();
            $table->string('complement_adresse')->nullable();
            $table->string('code_postal', 10)->nullable();
            $table->string('ville', 100)->nullable();
            $table->string('pays', 2)->default('FR');
            $table->string('telephone', 30)->nullable();
            $table->string('email', 150)->nullable();
            // Qui a créé la fiche et qui l'a modifiée, archivée ou
            // restaurée en dernier, avec leur nom figé (voir
            // FigeLeNomDeSesAuteurs), et le magasin où chacun l'a fait,
            // posé depuis le magasin actif (voir Fournisseur::booted()) :
            // la garde des magasins ouverts refuse un compte d'un cabinet
            // lié ou un expert-comptable de la société dans un magasin que
            // le client ne lui ouvre pas (voir
            // GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN et
            // MAGASIN_DE_L_AUTEUR). Ces magasins ne se montrent que dans
            // l'espace de la société. Nul veut dire « l'espace de la
            // société » : une écriture faite hors d'un magasin, que la base
            // n'accepte que du propriétaire ou d'un administrateur coché
            // « Gérer les fournisseurs de la société » (voir
            // GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN) ; la clé
            // composée vers les magasins ne contrôle que les magasins non
            // nuls.
            $table->foreignId('cree_par')->nullable()->constrained('users')->restrictOnDelete();
            $table->string('cree_par_nom')->nullable();
            $table->unsignedBigInteger('cree_dans_magasin_id')->nullable();
            $table->foreignId('modifie_par')->nullable()->constrained('users')->restrictOnDelete();
            $table->string('modifie_par_nom')->nullable();
            $table->unsignedBigInteger('modifie_dans_magasin_id')->nullable();
            $table->timestamps();
            // Un fournisseur ne se supprime pas : il s'archive, ses factures
            // et ses produits le gardent, et il se restaure, seulement dans
            // l'espace de la société, jamais dans un magasin : la base
            // refuse une fiche qui naît archivée, et tout changement de
            // cette date qui ne s'écrit pas hors d'un magasin au nom du
            // propriétaire ou d'un administrateur actif coché « Gérer les
            // fournisseurs de la société » (voir
            // GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE et
            // GererLesFournisseursDeLaSocieteAction). Aucune ligne ne
            // s'efface jamais de la table, ni ne se vide (voir plus bas).
            $table->softDeletes();

            $table->unique(['societe_id', 'siret']);
            $table->index(['societe_id', 'nom']);

            // La clé que visent les produits et les factures d'achat des
            // magasins de la société (voir les migrations
            // create_produits_table et create_factures_achat_table).
            $table->unique(['societe_id', 'id']);

            $table->foreign(['societe_id', 'cree_dans_magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
            $table->foreign(['societe_id', 'modifie_dans_magasin_id'])->references(['societe_id', 'id'])->on('magasins')->restrictOnDelete();
        });

        GardesDesCabinets::poserLesMagasinsOuverts('fournisseurs');
        GardesDesCabinets::poser(GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN);
        GardesDesCabinets::poser(GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE);

        // Une fiche ne se supprime jamais, elle s'archive : la base refuse
        // de l'effacer et de vider la table, même par une requête qui ne
        // passe pas par le modèle (forceDeleteQuietly(), DB::table(),
        // requête brute), et même pour une fiche qu'aucun achat ni aucun
        // produit ne retient encore par une clé étrangère.
        DeclencheursDeProtection::sansSuppression('fournisseurs');

        // Une fiche reste pour toujours celle de sa société : la base
        // refuse tout changement de societe_id, même par une requête qui
        // ne passe pas par le modèle, et même pour une fiche qu'aucun
        // achat, aucun produit ni aucun magasin d'écriture ne rattache
        // encore à sa société par une clé composée.
        DeclencheursDeProtection::colonneFigee('fournisseurs', 'societe_id');

        // La naissance d'une fiche reste celle qu'elle a eue : qui l'a
        // créée, son nom figé, le magasin de sa création (nul : l'espace
        // de la société) et l'instant de sa création. La base refuse de
        // les changer, de les effacer et d'en poser un sur une colonne
        // restée nulle, même par une requête qui ne passe pas par le
        // modèle : seule la dernière écriture (modifie_par, son nom, son
        // magasin et updated_at) suit la fiche. Ces colonnes ne se
        // déplacent ainsi jamais vers un magasin que la personne ne voit
        // pas, ni vers une date qui cacherait une écriture à la
        // vérification de l'isolation (voir ControlesDeLaBase).
        foreach (['cree_par', 'cree_par_nom', 'cree_dans_magasin_id', 'created_at'] as $colonne) {
            DeclencheursDeProtection::colonneFigee('fournisseurs', $colonne, poseeSeulementSi: 'FALSE');
        }
    }

    public function down(): void
    {
        GardesDesCabinets::retirer(GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE);
        GardesDesCabinets::retirer(GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN);
        GardesDesCabinets::retirerLesMagasinsOuverts('fournisseurs');
        Schema::dropIfExists('fournisseurs');
        DeclencheursDeProtection::retirer('fournisseurs');
        DeclencheursDeProtection::retirerLaColonneFigee('fournisseurs', 'societe_id');

        foreach (['cree_par', 'cree_par_nom', 'cree_dans_magasin_id', 'created_at'] as $colonne) {
            DeclencheursDeProtection::retirerLaColonneFigee('fournisseurs', $colonne);
        }
    }
};

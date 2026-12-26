<?php

namespace App\Filament\Societe\Resources\FournisseurDeLaSocieteResource\Pages;

use App\Domain\Contacts\Actions\GererLesFournisseursDeLaSocieteAction;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CompteConnecte;
use App\Domain\Tenancy\Support\ValeursLues;
use App\Filament\App\Resources\FournisseurResource;
use App\Filament\Concerns\GereLesExceptionsMetier;
use App\Filament\Concerns\SignaleUneLigneDisparue;
use App\Filament\Societe\Resources\FournisseurDeLaSocieteResource;
use Filament\Actions\CreateAction;
use Filament\Resources\Pages\ListRecords;
use Filament\Support\Enums\MaxWidth;
use Illuminate\Contracts\Support\Htmlable;

/**
 * Les fournisseurs de la société : la liste, avec la recherche, le filtre
 * « Archivés » et, par ligne, « Voir », « Modifier », « Archiver » et
 * « Restaurer » ; la création d'une fiche dans la fenêtre « Nouveau
 * fournisseur », par l'action du domaine, qui relit sous verrou la
 * société, l'auteur et la fiche (voir GererLesFournisseursDeLaSocieteAction) :
 * un refus se lit en notification et la fenêtre reste ouverte.
 */
class ListFournisseursDeLaSociete extends ListRecords
{
    use GereLesExceptionsMetier, SignaleUneLigneDisparue;

    protected static string $resource = FournisseurDeLaSocieteResource::class;

    public function getSubheading(): string|Htmlable|null
    {
        return 'Une fiche sert à tous les magasins de la société ; seule cette page archive et restaure.';
    }

    protected function getHeaderActions(): array
    {
        return [
            CreateAction::make()
                ->label('Nouveau fournisseur')
                ->modalHeading('Nouveau fournisseur')
                ->modalSubmitActionLabel('Créer')
                ->modalWidth(MaxWidth::FourExtraLarge)
                ->createAnother(false)
                ->form(FournisseurResource::champsDeLaFiche(FournisseurDeLaSocieteResource::SIRET_PRIS))
                ->successNotificationTitle('Fournisseur créé.')
                ->using(fn (array $data): Fournisseur => static::executerOuInterrompre(
                    fn (): Fournisseur => FournisseurDeLaSocieteResource::avecLeRefusDeLaSociete(
                        fn (): Fournisseur => app(GererLesFournisseursDeLaSocieteAction::class)->creer(CompteConnecte::exiger(), app(TenantContext::class)->societe(), ValeursLues::champs($data)),
                    ),
                )),
        ];
    }
}

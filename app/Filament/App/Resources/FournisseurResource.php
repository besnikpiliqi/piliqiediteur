<?php

namespace App\Filament\App\Resources;

use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Rules\HorsDeLEntrepriseDuMagasin;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Facturation\Rules\NumeroTvaAuFormat;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Filament\App\Resources\FournisseurResource\Pages;
use App\Filament\Concerns\ArchiveLaFiche;
use App\Filament\Concerns\SupprimeEnMasseLigneParLigne;
use Filament\Forms\Components\Section;
use Filament\Forms\Components\TextInput;
use Filament\Forms\Form;
use Filament\Resources\Resource;
use Filament\Tables;
use Filament\Tables\Table;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Validation\Rules\Unique;

class FournisseurResource extends Resource
{
    use ArchiveLaFiche, SupprimeEnMasseLigneParLigne;

    protected static ?string $model = Fournisseur::class;

    /**
     * Un fournisseur est de la société, proposé dans chacun de ses magasins
     * (voir Fournisseur) : la ressource n'est pas limitée au magasin par
     * Filament, qui filtrerait par une relation magasin qu'il n'a plus ;
     * SocieteScope limite ses requêtes à la société du magasin, et
     * FournisseurPolicy exige que la fiche soit de cette société.
     */
    protected static bool $isScopedToTenant = false;

    protected static ?string $navigationIcon = 'heroicon-o-truck';

    protected static ?string $navigationGroup = 'Achats';

    protected static ?string $modelLabel = 'fournisseur';

    protected static ?string $pluralModelLabel = 'fournisseurs';

    public static function form(Form $form): Form
    {
        return $form->schema([
            Section::make('Identité')->schema([
                TextInput::make('nom')->required()->maxLength(150)->columnSpanFull(),
                TextInput::make('siret')
                    ->label('SIRET')
                    ->maxLength(14)
                    ->regex('/^\d{14}$/')
                    // Unique dans la société, archivés compris, comme l'index
                    // unique (societe_id, siret) de la table : un fournisseur
                    // archivé, ou créé dans un autre magasin de la société,
                    // se retrouve et se restaure depuis la liste plutôt que
                    // d'être recréé. La fiche ignorée est celle que le
                    // formulaire modifie, jamais l'enregistrement d'un
                    // formulaire parent : dans la fenêtre « Nouveau
                    // fournisseur » d'une facture d'achat, ignoreRecord
                    // ignorerait le fournisseur de même identifiant que la
                    // facture.
                    ->unique(
                        table: Fournisseur::class,
                        ignorable: fn (?Model $record): ?Fournisseur => $record instanceof Fournisseur ? $record : null,
                        modifyRuleUsing: fn (Unique $rule): Unique => $rule->where('societe_id', CleDuModele::de(app(TenantContext::class)->societe())),
                    )
                    // Acheter à un autre magasin de la même société n'est
                    // pas un achat (voir HorsDeLEntrepriseDuMagasin).
                    ->rule(new HorsDeLEntrepriseDuMagasin('Ce SIRET est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.'))
                    ->validationMessages([
                        'regex' => 'Le SIRET compte 14 chiffres, sans espace.',
                        'unique' => DoublonDUneFiche::SIRET_PRIS,
                    ]),
                // Saisi avec ses séparateurs s'il le faut : il s'enregistre
                // sans eux (voir NumeroTvaNormalise). Le SIRET étant
                // facultatif, le n° de TVA écarte lui aussi l'entreprise du
                // magasin.
                TextInput::make('numero_tva')
                    ->label('N° TVA intracommunautaire')
                    ->maxLength(20)
                    ->rule(new NumeroTvaAuFormat)
                    ->rule(new HorsDeLEntrepriseDuMagasin('Ce n° de TVA est celui de votre propre entreprise : un achat entre magasins d\'une même société n\'est pas un achat.')),
            ])->columns(2),

            Section::make('Coordonnées')->schema([
                TextInput::make('adresse')->maxLength(255)->columnSpanFull(),
                TextInput::make('complement_adresse')->label('Complément d\'adresse')->maxLength(255)->columnSpanFull(),
                TextInput::make('code_postal')->label('Code postal')->maxLength(10),
                TextInput::make('ville')->maxLength(100),
                TextInput::make('pays')->label('Pays')->maxLength(2)->default('FR'),
                TextInput::make('telephone')->tel()->maxLength(30),
                TextInput::make('email')->email()->maxLength(150),
            ])->columns(2),
        ]);
    }

    public static function table(Table $table): Table
    {
        return $table
            ->columns([
                Tables\Columns\TextColumn::make('nom')->rechercheSansAccents()->sortable(),
                Tables\Columns\TextColumn::make('siret')->label('SIRET')->rechercheSansAccents(),
                Tables\Columns\TextColumn::make('email'),
            ])
            ->filters([
                static::filtreDesArchives(),
            ])
            ->actions([
                Tables\Actions\EditAction::make(),
                static::actionRestaurer(),
            ])
            ->bulkActions([
                Tables\Actions\BulkActionGroup::make([
                    static::archivageEnMasse(),
                ]),
            ]);
    }

    public static function getPages(): array
    {
        return [
            'index' => Pages\ListFournisseurs::route('/'),
            'create' => Pages\CreateFournisseur::route('/create'),
            'edit' => Pages\EditFournisseur::route('/{record}/edit'),
        ];
    }
}

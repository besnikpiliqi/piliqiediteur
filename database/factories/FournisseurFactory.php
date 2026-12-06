<?php

namespace Database\Factories;

use App\Domain\Contacts\Models\Fournisseur;
use Illuminate\Database\Eloquent\Factories\Factory;

/**
 * Un fournisseur est de la société et ne s'écrit que dans un de ses
 * magasins (voir Fournisseur::booted()) : la fabrique s'appelle avec un
 * magasin actif ; un test de l'espace de la société crée d'abord ses
 * fournisseurs dans un magasin (runAs).
 *
 * @extends Factory<Fournisseur>
 */
class FournisseurFactory extends Factory
{
    protected $model = Fournisseur::class;

    public function definition(): array
    {
        return [
            'nom' => fake()->company(),
            'siret' => fake()->unique()->numerify('##############'),
            // Toujours au format que le formulaire accepte (TextInput::tel()) :
            // fr_FR tire aussi « +33 (0)X … », qu'il refuserait.
            'telephone' => fake()->numerify('01 ## ## ## ##'),
            'email' => fake()->companyEmail(),
            'pays' => 'FR',
        ];
    }
}

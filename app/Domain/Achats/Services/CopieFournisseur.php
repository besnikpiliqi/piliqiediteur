<?php

namespace App\Domain\Achats\Services;

use App\Domain\Contacts\Models\Fournisseur;

/**
 * Le fournisseur tel qu'une facture d'achat le garde : son nom, son SIRET,
 * son n° de TVA, son adresse et son pays. Une facture d'achat en prend la
 * copie sur la fiche du fournisseur à sa validation, et la reprend de la
 * nouvelle fiche quand sa correction change de fournisseur (voir
 * FactureAchat::figerLeFournisseur()) ; ses avoirs fournisseur lisent la
 * sienne. La fiche, commune aux magasins de la société, peut changer
 * ensuite : la fiche de saisie, les récapitulatifs, les téléchargements et
 * les déclarations d'un achat validé lisent toujours sa copie, jamais la
 * fiche ; un brouillon lit la fiche.
 */
final readonly class CopieFournisseur
{
    public function __construct(
        public string $nom,
        public ?string $siret,
        public ?string $numeroTva,
        public ?string $adresse,
        public ?string $complementAdresse,
        public ?string $codePostal,
        public ?string $ville,
        public string $pays,
    ) {}

    /**
     * La copie de la fiche telle qu'elle est enregistrée : l'action qui la
     * prend l'a relue sous un verrou partagé (voir
     * ValiderFactureAchatAction), et la base vérifie que la copie l'égale
     * (voir GardesDeLIdentiteDuFournisseur).
     */
    public static function depuisFournisseur(Fournisseur $fournisseur): self
    {
        return new self(
            nom: $fournisseur->nom,
            siret: $fournisseur->siret,
            numeroTva: $fournisseur->numero_tva,
            adresse: $fournisseur->adresse,
            complementAdresse: $fournisseur->complement_adresse,
            codePostal: $fournisseur->code_postal,
            ville: $fournisseur->ville,
            pays: $fournisseur->pays,
        );
    }

    /**
     * La copie champ par champ, sous les noms de la fiche du fournisseur :
     * les colonnes fournisseur_* d'une facture d'achat validée la reprennent
     * préfixées (voir FactureAchat::figerLeFournisseur()).
     *
     * @return array{nom: string, siret: string|null, numero_tva: string|null, adresse: string|null, complement_adresse: string|null, code_postal: string|null, ville: string|null, pays: string}
     */
    public function enTableau(): array
    {
        return [
            'nom' => $this->nom,
            'siret' => $this->siret,
            'numero_tva' => $this->numeroTva,
            'adresse' => $this->adresse,
            'complement_adresse' => $this->complementAdresse,
            'code_postal' => $this->codePostal,
            'ville' => $this->ville,
            'pays' => $this->pays,
        ];
    }

    /**
     * Ce que la fiche de saisie imprime du fournisseur, sans ligne vide :
     * son nom, puis son SIRET et son n° de TVA quand ils sont renseignés.
     *
     * @return list<string>
     */
    public function lignesImprimees(): array
    {
        return array_values(array_filter([
            $this->nom,
            filled($this->siret) ? 'SIRET '.$this->siret : null,
            filled($this->numeroTva) ? 'N° de TVA '.$this->numeroTva : null,
        ]));
    }

    /**
     * L'identifiant du fournisseur que le récapitulatif écrit dans sa
     * colonne « Identifiant du tiers » : son SIRET, à défaut son n° de TVA,
     * sinon rien.
     */
    public function identifiant(): string
    {
        return $this->siret ?? $this->numeroTva ?? '';
    }
}

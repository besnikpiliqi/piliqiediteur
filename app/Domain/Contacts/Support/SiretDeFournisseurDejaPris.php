<?php

namespace App\Domain\Contacts\Support;

use LogicException;
use Throwable;

/**
 * Le refus d'un SIRET de fournisseur qu'une autre personne vient
 * d'enregistrer dans la société, peut-être archivé (voir
 * DoublonDUneFiche::refus()). Il garde son type pour que chaque écran le
 * reconnaisse sans comparer son message, et le dise avec la phrase de son
 * contexte : celle d'un magasin par défaut (DoublonDUneFiche::SIRET_PRIS),
 * celle de l'espace de la société pour la page qui restaure les fiches
 * (voir FournisseurDeLaSocieteResource::SIRET_PRIS).
 */
final class SiretDeFournisseurDejaPris extends LogicException
{
    public function __construct(string $message = DoublonDUneFiche::SIRET_PRIS, ?Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }

    /**
     * Le même refus, dit avec la phrase d'un autre contexte.
     */
    public function dit(string $phrase): self
    {
        return new self($phrase, $this);
    }
}

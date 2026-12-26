<?php

namespace App\Domain\Contacts\Support;

use Locale;

/**
 * Le nom français d'un pays que l'écran affiche à la place de son code à
 * deux lettres (« FR » s'affiche « France »). Un code que l'extension intl
 * ne connaît pas s'affiche tel quel, jamais un texte d'erreur.
 */
final class NomDuPays
{
    public static function de(?string $code): ?string
    {
        if ($code === null || trim($code) === '') {
            return null;
        }

        $code = strtoupper(trim($code));
        $nom = Locale::getDisplayRegion('-'.$code, 'fr');

        if ($nom === false || $nom === '' || $nom === $code || str_contains($nom, 'inconnu') || str_contains($nom, 'indéterminé')) {
            return $code;
        }

        return $nom;
    }
}

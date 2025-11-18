"""
Module de détection de palindromes.

Ce module fournit une fonction ispalindrome() permettant de déterminer
si une chaîne de caractères est un palindrome, en gérant également
les accents et la ponctuation. Une fonction main() propose quelques
tests simples.
"""

import unicodedata


def ispalindrome(s):
    """
    Détermine si une chaîne de caractères est un palindrome.

    La fonction :
    - met la chaîne en minuscules,
    - retire les accents via la normalisation Unicode,
    - supprime tout caractère non alphanumérique,
    - compare la chaîne nettoyée avec son miroir (slicing s[::-1]).

    Args:
        s (str): La chaîne de caractères à tester.

    Returns:
        bool: True si la chaîne est un palindrome, False sinon.
    """
    # Normalisation : passage en minuscules
    s = s.lower()

    # Désaccentuation (suppression des marques diacritiques)
    s = ''.join(
        c for c in unicodedata.normalize('NFD', s)
        if unicodedata.category(c) != 'Mn'
    )

    # Suppression des espaces et ponctuations (on garde seulement a-z, 0-9)
    s = ''.join(c for c in s if c.isalnum())

    # Test du palindrome en comparant avec la version inversée
    return s == s[::-1]


def main():
    """
    Fonction principale effectuant quelques tests de vérification.

    Elle parcourt une liste de mots et expressions et affiche pour chacun
    le résultat de l'appel à ispalindrome().
    """
    mots = [
        "radar", "kayak", "level", "rotor", "civique",
        "déifié", "été", "Engage le jeu que je le gagne"
    ]

    for s in mots:
        print(s, "→", ispalindrome(s))


if __name__ == "__main__":
    main()

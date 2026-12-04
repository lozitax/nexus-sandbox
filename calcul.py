"""Fonctions de calcul simples."""

import math


def somme_paire(nombres: list[int]) -> int:
    """Renvoie la somme des nombres pairs de la liste.

    Args:
        nombres: liste d'entiers (positifs ou négatifs).

    Returns:
        La somme des entiers pairs, ou 0 si la liste est vide
        ou ne contient aucun nombre pair.
    """
    return sum(n for n in nombres if n % 2 == 0)


def moyenne(nombres: list[float]) -> float:
    """Renvoie la moyenne arithmétique de la liste.

    Args:
        nombres: liste de nombres.

    Returns:
        La moyenne des nombres.

    Raises:
        ValueError: si la liste est vide.
    """
    if not nombres:
        raise ValueError("la liste ne doit pas être vide")
    return sum(nombres) / len(nombres)


def mediane(nombres: list[float]) -> float:
    """Renvoie la médiane de la liste (la liste n'est pas modifiée).

    Args:
        nombres: liste de nombres, dans n'importe quel ordre.

    Returns:
        L'élément central pour une longueur impaire (le type de l'élément
        est conservé : un int reste un int), ou la moyenne des deux éléments
        centraux pour une longueur paire (toujours un float).
        Avec des infinis, [inf, inf] donne inf et [-inf, inf] donne nan.

    Raises:
        ValueError: si la liste est vide ou contient un NaN.
    """
    if len(nombres) == 0:
        raise ValueError("la liste ne doit pas être vide")
    if any(math.isnan(n) for n in nombres):
        raise ValueError("la liste ne doit pas contenir de NaN")
    triees = sorted(nombres)
    milieu = len(triees) // 2
    if len(triees) % 2 == 1:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2

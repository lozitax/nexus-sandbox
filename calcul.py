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
    """Renvoie la médiane de la liste.

    Args:
        nombres: liste de nombres, dans n'importe quel ordre.

    Returns:
        La valeur centrale de la liste triée, ou la moyenne des deux
        valeurs centrales si le nombre d'éléments est pair.

    Raises:
        ValueError: si la liste est vide.
    """
    if not nombres:
        raise ValueError("la liste ne doit pas être vide")
    triees = sorted(nombres)
    milieu = len(triees) // 2
    if len(triees) % 2 == 1:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def etendue(nombres: list[float]) -> float:
    """Renvoie l'écart entre le maximum et le minimum de la liste.

    Args:
        nombres: liste de nombres.

    Returns:
        max(nombres) - min(nombres).

    Raises:
        ValueError: si la liste est vide.
    """
    if not nombres:
        raise ValueError("la liste ne doit pas être vide")
    return max(nombres) - min(nombres)


def ecart_type(nombres: list[float]) -> float:
    """Renvoie l'écart type de population de la liste.

    Args:
        nombres: liste de nombres.

    Returns:
        La racine carrée de la variance (division par n, pas n - 1).

    Raises:
        ValueError: si la liste est vide.
    """
    m = moyenne(nombres)
    variance = sum((n - m) ** 2 for n in nombres) / len(nombres)
    return math.sqrt(variance)

"""Fonctions de calcul simples."""


def somme_paire(nombres: list[int]) -> int:
    """Renvoie la somme des nombres pairs de la liste.

    Args:
        nombres: liste d'entiers (positifs ou négatifs).

    Returns:
        La somme des entiers pairs, ou 0 si la liste est vide
        ou ne contient aucun nombre pair.
    """
    return sum(n for n in nombres if n % 2 == 0)

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # noqa: E402

from calcul import moyenne, somme_paire  # noqa: E402


def test_liste_vide():
    assert somme_paire([]) == 0


def test_que_des_impairs():
    assert somme_paire([1, 3, 5, 7]) == 0


def test_melange():
    assert somme_paire([1, 2, 3, 4, 5, 6]) == 12


def test_liste_avec_zero():
    # 0 est pair et ne change pas la somme
    assert somme_paire([0, 1, 2, 3]) == 2
    assert somme_paire([0]) == 0


def test_nombres_negatifs():
    assert somme_paire([-2, -3, -4, 5, 0]) == -6


def test_moyenne_simple():
    assert moyenne([1, 2, 3, 4]) == 2.5


def test_moyenne_un_element():
    assert moyenne([7.5]) == 7.5


def test_moyenne_negatifs():
    assert moyenne([-2, 2, -4, 4]) == 0


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from slugify import slugify


def test_exemple():
    assert slugify("Été à Paris !") == "ete-a-paris"


def test_accents():
    assert slugify("çéèêëàùôîï") == "ceeeeauoii"


def test_majuscules():
    assert slugify("HELLO World") == "hello-world"


def test_espaces_et_ponctuation_multiples():
    assert slugify("a   b,,, c...d") == "a-b-c-d"


def test_tirets_de_bord():
    assert slugify("--  hello --") == "hello"


def test_chaine_vide():
    assert slugify("") == ""


def test_sans_alphanumerique():
    assert slugify("!?- ...") == ""


def test_chiffres_conserves():
    assert slugify("Top 10") == "top-10"


@pytest.mark.parametrize("valeur", [None, 42, b"abc", ["a"]])
def test_entree_non_str(valeur):
    with pytest.raises(TypeError):
        slugify(valeur)

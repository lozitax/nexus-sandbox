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


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("œuvre", "oeuvre"),
        ("Cœur", "coeur"),
        ("Straße", "strasse"),
        ("Łódź", "lodz"),
        ("Æon", "aeon"),
        ("Øresund", "oresund"),
        ("Đorđe", "dorde"),
    ],
)
def test_lettres_sans_decomposition(texte, attendu):
    assert slugify(texte) == attendu


def test_apostrophe_typographique_separe():
    assert slugify("l’été") == "l-ete"


def test_script_non_latin_donne_vide():
    assert slugify("日本語") == ""


def test_compatibilite():
    assert slugify("ﬁn ①") == "fin-1"


def test_underscore_est_un_separateur():
    assert slugify("a_b") == "a-b"


@pytest.mark.parametrize("valeur", [None, 42, b"abc", ["a"]])
def test_entree_non_str(valeur):
    with pytest.raises(TypeError):
        slugify(valeur)

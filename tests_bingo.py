from bingo import *


def test_creer_carte():
    carte = creer_carte()

    assert len(carte) == 5
    for ligne in carte:
        assert len(ligne) == 5

def test_case_free():
    carte = creer_carte()
    assert carte[2][2] == "FREE"

def test_victoire():
    grille_diagonale = [
        ["X", 2,   3,   4,   5],
        [6,  "X",  8,   9,   10],
        [11,  12, "FREE", 14, 15],
        [16,  17,  18, "X",  20],
        [21,  22,  23,  24, "X"]
    ]
    assert verifier_victoire(grille_diagonale) == True
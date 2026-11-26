import pytest
import bingo



def creer_grille_test():
    grille = [list(range(i * 5 + 1, (i + 1) * 5 + 1)) for i in range(5)]
    grille[2][2] = "FREE"
    return grille


# Tests pour creer_carte_bingo()
def test_creer_carte_bingo():
    grille = bingo.creer_carte_bingo()

    # Vérifie que la grille est de taille 5x5
    assert len(grille) == 5
    for ligne in grille:
        assert len(ligne) == 5

    # Vérifie que la case centrale est "FREE"
    assert grille[2][2] == "FREE"




# Tests pour marquer_numero()
def test_marquer_numero_present():
    grille = creer_grille_test()
    # Le chiffre 12 est à la ligne 2, colonne 1
    resultat = bingo.marquer_numero(grille, 12)

    assert resultat is True
    assert grille[2][1] == "X"


def test_marquer_numero_absent():
    grille = creer_grille_test()
    # 99 est hors de la plage 1-75
    resultat = bingo.marquer_numero(grille, 99)

    assert resultat is False


# Tests pour verifier_carte_bingo()
def test_verifier_carte_aucune_victoire():
    grille = creer_grille_test()
    assert bingo.verifier_carte_bingo(grille) is False


def test_verifier_carte_victoire_ligne():
    grille = creer_grille_test()
    grille[0] = ["X", "X", "X", "X", "X"]
    assert bingo.verifier_carte_bingo(grille) is True


def test_verifier_carte_victoire_ligne_avec_free():
    grille = creer_grille_test()
    grille[2] = ["X", "X", "FREE", "X", "X"]
    assert bingo.verifier_carte_bingo(grille) is True


def test_verifier_carte_victoire_colonne():
    grille = creer_grille_test()
    for i in range(5):
        grille[i][3] = "X"
    assert bingo.verifier_carte_bingo(grille) is True


def test_verifier_carte_victoire_diagonale_1():
    grille = creer_grille_test()
    for i in (0, 1, 3, 4):
        grille[i][i] = "X"
    assert bingo.verifier_carte_bingo(grille) is True


def test_verifier_carte_victoire_diagonale_2():
    grille = creer_grille_test()
    for i in (0, 1, 3, 4):
        grille[i][4 - i] = "X"
    assert bingo.verifier_carte_bingo(grille) is True


# - PSEUDOCODE BINGO -

# ********************************************
# creer_carte : Fonction qui génère une grille de bingo 5x5 avec des nombres uniques aléatoires et une case FREE au centre.
# afficher_grille : Fonction qui affiche la grille de bingo formattée dans la console avec l'entête BINGO.
# verifier_victoire : Fonction qui vérifie si une ligne, une colonne ou une diagonale est complétée avec des X ou FREE.
# jeu_principal : Boucle principale qui gère le tirage des numéros, la mise à jour de la carte et la fin de partie.
# ************** Variables *******************
# carte : Grille de bingo du joueur (ls)
# deja_tires : Liste des numéros déjà pigés (ls)
# gagne : Indique si le joueur a complété un bingo (bool)
# tours : Compteur du nombre de numéros tirés (int)
# num : Numéro aléatoire pigé à chaque tour (int)
# trouve : Indique si le numéro pigé est présent sur la carte (bool)
# ********************************************

import random

# creer la carte
def creer_carte():
    """
    Fonction qui génère une grille de bingo 5x5 avec des nombres uniques aléatoires et une case FREE au centre.
    :return:
    """
    grille = [] # https://projets420.gitbook.io/notes-de-cours/les-collections-de-donnees/les-listes
    numeros_utilises = []
    for i in range(5):
        ligne = []
        for j in range(5):
            nb = random.randint(1, 75) # https://projets420.gitbook.io/notes-de-cours/exercices-introductifs/exercices-datetime-math-et-random
            while nb in numeros_utilises:
                nb = random.randint(1, 75)
            numeros_utilises.append(nb)
            ligne.append(nb)
        grille.append(ligne)
    grille[2][2] = "FREE"
    return grille

def afficher_grille(grille):
    """
    Fonction qui affiche la grille de bingo formattée dans la console avec l'entête BINGO.
    :param grille: Retour
    :return:
    """
    print("B    I    N    G    O")
    for ligne in grille:
        texte = ""
        for case in ligne:
            if len(str(case)) == 1:
                texte += str(case) + "    "
            elif len(str(case)) == 2:
                texte += str(case) + "   "
            else:
                texte += str(case) + " "
        print(texte)

def verifier_victoire(grille):
    """
    Fonction qui vérifie si une ligne, une colonne ou une diagonale est complétée avec des X ou FREE.
    :param grille:
    :return:
    """
    # lignes
    for i in range(5):
        if grille[i][0] in ["X", "FREE"] and grille[i][1] in ["X", "FREE"] and grille[i][2] in ["X", "FREE"] and grille[i][3] in ["X", "FREE"] and grille[i][4] in ["X", "FREE"]:
            return True
    # colonnes
    for j in range(5):
        if grille[0][j] in ["X", "FREE"] and grille[1][j] in ["X", "FREE"] and grille[2][j] in ["X", "FREE"] and grille[3][j] in ["X", "FREE"] and grille[4][j] in ["X", "FREE"]:
            return True
    # diagonales
    if grille[0][0] in ["X", "FREE"] and grille[1][1] in ["X", "FREE"] and grille[3][3] in ["X", "FREE"] and grille[4][4] in ["X", "FREE"]:
        return True
    if grille[0][4] in ["X", "FREE"] and grille[1][3] in ["X", "FREE"] and grille[3][1] in ["X", "FREE"] and grille[4][0] in ["X", "FREE"]:
        return True
    return False

# jeu principal
if __name__ == "__main__":

    carte = creer_carte()
    deja_tires = []
    gagne = False
    tours = 0

    print("Bienvenue au Bingo!")
    afficher_grille(carte)

    while gagne == False:
        input("Appuie sur Enter pour piger un nombre...")
        num = random.randint(1, 75)
        while num in deja_tires:
            num = random.randint(1, 75)
        deja_tires.append(num)
        tours += 1
        print("Le numero est:", num)

        trouve = False
        for i in range(5):
            for j in range(5):
                if carte[i][j] == num:
                    carte[i][j] = "X"
                    trouve = True

        if trouve == True:
            print("Tu l'as!")
            afficher_grille(carte)
            if verifier_victoire(carte) == True:
                print("BINGO!! T'as gagne en", tours, "tours!")
                gagne = True
        else:
            print("Pas sur ta carte...")

# - PSEUDOCODE BINGO -

# ********************************************
# carte_bingo : Fonction qui génère visuellement la carte bingo du joueur.
# ********************************************
# Entrées :
# Sorties :
# ********************************************
# --Début--
#
#
# --Fin--
#
#
#
# ********************************************
# tirage_chiffre : Fonction qui tire un chiffre et vérifie si elle est dans la carte du joueur.
# ************** Variables *******************
# Entrées : chiffre_choisi (float), liste_actuelle (ls)
# Sorties : liste_actuelle (ls)
# ********************************************
# --Début--
#
# --Fin--
#
#
# ********************************************
# vérification_carte : Fonction qui vérifie si la combinaison de chiffres gagne.
# ************** Variables *******************
# Entrées :
# Sorties :
# ********************************************
# --Début--
#
# --Fin--
#
#
# ********************************************
# Programme Principal
# ************** Variables *******************
# Entrées : nom (str), prenom (str), Nb_essais (int), score (float), chiffre_choisi (int) liste_actuelle (ls
# Intermédiaires :
# Sorties :
# ********************************************
# --Début--
#
#
# --Fin--

import random

def creer_carte_bingo():
    nombres = random.sample(range(1, 76), 25)
    grille = [nombres[i * 5:(i + 1) * 5] for i in range(5)]
    grille[2][2] = "FREE"
    return grille

def afficher_carte_bingo(grille):
    print("\n  B    I    N    G    O")
    print("-" * 25)
    for ligne in grille:
        # Formate chaque élément sur 4 caractères pour aligner les colonnes
        print(" ".join(f"{str(case):^4}" for case in ligne))
    print("-" * 25)

def marquer_numero(grille, numero):
    for i in range(5):
        for j in range(5):
            if grille[i][j] == numero:
                grille[i][j] = "X"
                return True
    return False

def verifier_carte_bingo(grille):
    symboles_valides = ("X", "FREE")

    # Vérifier les lignes et les colonnes
    for i in range(5):
        if all(case in symboles_valides for case in grille[i]):
            return True
        if all(grille[ligne][i] in symboles_valides for ligne in range(5)):
            return True

    # Vérifier les deux diagonales
    if all(grille[i][i] in symboles_valides for i in range(5)):
        return True
    if all(grille[i][4 - i] in symboles_valides for i in range(5)):
        return True

    return False

def jouer_bingo():
    ma_grille = creer_carte_bingo()

    # Crée un boulier avec les nombres de 1 à 75 mélangés
    boulier = list(range(1, 76))
    random.shuffle(boulier)

    tours = 0
    print("=== DÉBUT DE LA PARTIE DE BINGO ===")
    afficher_carte_bingo(ma_grille)

    # Boucle principale du jeu
    while boulier:

        input("\nAppuyez sur Entrée pour tirer un numéro...")

        numero_tire = boulier.pop()
        tours += 1
        print(f"Tour {tours} - Numéro tiré : {numero_tire}")

        if marquer_numero(ma_grille, numero_tire):
            print(f"Super ! Le {numero_tire} est sur votre grille !")
            afficher_carte_bingo(ma_grille)

            # On vérifie la victoire uniquement si un numéro vient d'être coché
            if verifier_carte_bingo(ma_grille):
                print(f"\nBINGO ! Vous avez gagné en {tours} tours !")
                break
        else:
            print("Ce numéro n'est pas dans votre grille.")


if __name__ == "__main__":
    jouer_bingo()
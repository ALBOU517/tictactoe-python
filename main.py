from game import *



# Initialisation
taille = int(input("Choisissez la taille de la grille : "))
mon_jeu = TicTacToe(taille)

# Lancement
mon_jeu.create_initial_grid()
mon_jeu.inserer_signe("X")








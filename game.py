class TicTacToe:
    """
    Classe gérant la logique d'un jeu de Tic-Tac-Toe de taille n x n.
    """

    def __init__(self, t: int):
        """
        Initialise une nouvelle partie.

        Args:
            t (int): La taille du côté de la grille (ex: 3 pour du 3x3).
        """
        self.grid_finale = []
        self.taille = t
        self.zone_interdite = []

    def create_initial_grid(self):
        """Génère une grille vide remplie de points ('.')."""
        for i in range(self.taille):
            grid_initiale = []
            for j in range(self.taille):
                grid_initiale.append('.')
            self.grid_finale.append(grid_initiale)

    def ligne_repetitive(self):
        """Affiche une ligne de séparation horizontale pour l'interface console."""
        for i in range(self.taille - 1):
            print("---+", end="")
        print("---")

    def print_grid(self):
        """Affiche l'état actuel de la grille dans la console avec mise en forme."""
        for h in range(self.taille):
            self.ligne_repetitive()
            for j in range(self.taille - 1):
                print("", self.grid_finale[h][j], "|", end="")
            print("", self.grid_finale[h][-1])
        self.ligne_repetitive()

    def inserer_signe(self, n: str):
        """
        Gère le tour d'un joueur : saisie, vérification et mise à jour de la grille.

        Args:
            n (str): Le symbole du joueur actuel ("X" ou "0").
        """
        print(f"Player {n}'s turn: ")

        # Gestion des entrées utilisateur avec validation
        row = int(input(f"Enter row (0-{self.taille - 1}):"))
        column = int(input(f"Enter column (0-{self.taille - 1}):"))

        while self.grid_finale[row][column] != ".":
            print("❌ Case déjà occupée. Veuillez insérer des coordonnées valides.")
            row = int(input(f"Enter row (0-{self.taille - 1}):"))
            column = int(input(f"Enter column (0-{self.taille - 1}):"))

        self.grid_finale[row][column] = n
        self.print_grid()

        # Vérification des conditions de fin de partie
        if self.tester_gagnant(n):
            return
        if self.match_nul():
            return

        # Alternance des joueurs et récursion
        n = "0" if n == "X" else "X"
        self.inserer_signe(n)

    def tester_gagnant(self, n: str) -> bool:
        """
        Vérifie si le joueur 'n' a gagné (lignes, colonnes ou diagonales).

        Args:
            n (str): Le symbole du joueur à tester.

        Returns:
            bool: True si le joueur a gagné, False sinon.
        """
        # 1. Vérification des lignes
        for ligne in self.grid_finale:
            if len(set(ligne)) == 1 and ligne[0] == n:
                print(f"🏆 Félicitation ! Joueur {n} a gagné !")
                return True

        # 2. Vérification des colonnes
        for i in range(self.taille):
            colonne_gagnant = []
            for ligne in self.grid_finale:
                colonne_gagnant.append(ligne[i])
            # Correction de la logique de comparaison
            if len(set(colonne_gagnant)) == 1 and colonne_gagnant[0] == n:
                print(f"🏆 Félicitation ! Joueur {n} a gagné !")
                return True

        # 3. Vérification des deux diagonales
        diag1, diag2 = [], []
        for i in range(self.taille):
            diag1.append(self.grid_finale[i][i])
            diag2.append(self.grid_finale[i][self.taille - i - 1])

        if (len(set(diag1)) == 1 and diag1[0] == n) or (len(set(diag2)) == 1 and diag2[0] == n):
            print(f"🏆 Félicitation ! Joueur {n} a gagné !")
            return True

        return False

    def match_nul(self) -> bool:
        """
        Vérifie si la grille est pleine sans vainqueur.

        Returns:
            bool: True si match nul, False s'il reste des cases vides.
        """
        for ligne in self.grid_finale:
            if "." in ligne:
                return False
        print("🤝 Ce match est un Draw !")
        return True
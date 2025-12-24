# 🎮 Tic-Tac-Toe Dynamique (n x n)

Un moteur de jeu Tic-Tac-Toe flexible développé en **Python**, permettant de jouer sur des grilles personnalisables de n'importe quelle dimension (3x3, 5x5, etc.). 

Ce projet démontre l'application des principes de la **Programmation Orientée Objet (POO)** et de la gestion de matrices en Python.

## 🚀 Fonctionnalités

- **Grille Dynamique** : Choisissez la taille de la grille au lancement de la partie.
- **Validation des Saisies** : Système anti-triche empêchant de jouer sur une case déjà occupée.
- **Moteur de Victoire Optimisé** : Détection des lignes, colonnes et diagonales via l'utilisation de `sets` pour une performance accrue.
- **Gestion du Match Nul** : Détection automatique quand la grille est pleine sans vainqueur.
- **Interface Console Propre** : Affichage dynamique de la grille avec bordures et symboles.

## 🛠️ Architecture Technique

Le projet est structuré de manière modulaire :
- `game.py` : Contient la classe `TicTacToe` (Logique métier, vérification des conditions de victoire).
- `main.py` : Point d'entrée du programme (Initialisation et boucle de jeu).

### Concepts clés utilisés :
- **POO** : Encapsulation de la logique de jeu dans une classe.
- **Récursion** : Gestion des tours de jeu via des appels récursifs contrôlés.
- **Algorithmique** : Parcours de listes imbriquées et calcul d'indices pour les diagonales inverses.
- **Type Hinting** : Utilisation des annotations de type pour une meilleure maintenance du code.

## 📦 Installation et Lancement

1. Cloner le dépôt :
   ```bash
   git clone [https://github.com/votre-utilisateur/tictactoe-python.git](https://github.com/votre-utilisateur/tictactoe-python.git)
   
2. Accéder au dossier :
    ```bash
    cd tictactoe-python
   
3. Lancer le jeu :
    ```bash
   python main.py
   
## 📖 Exemple d'utilisation
    ```
    Choisissez la taille de la grille : 3
    Player X's turn: 
    Enter row (0-2): 1
    Enter column (0-2): 1
    
    ---+---+---
     . | . | . 
    ---+---+---
     . | X | . 
    ---+---+---
     . | . | . 
    ---+---+---

## ✒️ Auteur

**_Ali Boustta_** - Développeur Python/C++/Java Passionné

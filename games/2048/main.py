# nombre de lignes de code : 325 (517)

# Importation des bibliothèques nécessaires
from eniseboard import *
from random import*
import csv
from PIL import Image
import atexit
import tkinter as tk
from tkinter import ttk
import time
from pathlib import Path

ASSET_DIR = Path(__file__).resolve().parent

def asset_path(filename):
    return str(ASSET_DIR / filename)

def tile_image(value):
    return asset_path(f"{value}.PNG")


# Déclaration des variables globales

global grille,lab1,lab2,ord1,ord2,score,high_score,closeprogram # grille: la grille de jeu, lab1, lab2, ord1, ord2 : les coordonnées des cellules où vont apparaître les prochaines tuiles.
grille = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]  # Initialisation de la grille de jeu
high_score = 0
score = 0
closeprogram = 0

##INDEX (Approximatif)
# Initialisation                                                 : Ligne 32 - 38
# Menu Principal                                                 : Ligne 42 - 96
# Clavier                                                        : Ligne 101 - 150
# Cases aléatoires                                               : Ligne 158 - 165
# Score                                                          : Ligne 170 - 196
# Leaderboard                                                    : Ligne 202 - 231
# Mouvement                                                      : Ligne 238 - 349
# Création d'un carré                                            : Ligne 356 - 368
# Game Over check                                                : Ligne 372 - 395
# Sauvegarde                                                     : Ligne 400 - 438
# Fermeture et fin d'une partie                                  : Ligne 444 - 465

## Intialisation du plateau

# Fonction qui initialise le jeu
def initialiser(board):
    board.console('Bienvenue au 2048-Enise. Touchez Z,Q,S,D ou les flèches pour commencer.')
    randomint()   # Appelle la fonction randomint() pour placer deux tuiles de valeur 2 sur la grille.
    board.setImage(lab1,ord1,tile_image(2))    # Affiche la première tuile de valeur 2 sur la grille.
    board.setImage(lab2,ord2,tile_image(2))    # Affiche la deuxième tuile de valeur 2 sur la grille.
    board.display('Score = ',score,color='black')

## Menu

def launch_new_game():
    global grille
    for i in range(len(grille)):
        for j in range(len(grille[0])):
            grille[i][j] = 0
    eniseboard(vsize = 4,hsize = 4,cell = 150,grid = True, bgcolor = '#cbbeb5',console=True,info=True,title='2048 - Faguet Deparday',init=initialiser,key=GestionClavier,close = endGame)

def Lancement_menu(board):
    global grille  # Utilisez le mot-clé global pour accéder à la variable globale "grille"
    # Afficher les messages de bienvenue et les options de menu
    board.display('                BIENVENUE     AU     2048     ENISE', color='#f9594d', row=1)
    board.display('              Un jeux codé par Maxence et Baptiste', color='white', row=4)
    board.display('                Veuillez Selectionner une option', color='white', row=6)
    board.display('                                    Nouvelle Partie ', color='white', row=9)
    board.display('                    Reprendre                   Reinitialiser', color='white', row=14)
    # Afficher des instructions pour les touches utiles
    board.console('Cliquez sur Play ou appuyez sur Entree/Espace pour commencer. En jeu: fleches, ZQSD ou WASD. Sauvegarder: L. Recommencer: R. Menu: M. Quitter: P.')
    # Afficher des images pour les options de menu
    board.setImage(2, 2, asset_path("play.png"))
    board.setImage(2, 1, asset_path("restart.png"))
    board.setImage(2, 3, asset_path("scoresheet.png"))

    # Lire les scores les plus élevés depuis un fichier
    try:
        with open("leaderboard.txt", "r") as file:
            high_scores = file.readlines()
    except FileNotFoundError:
        # S'il n'y a pas de fichier de scores élevés, afficher un message indiquant qu'aucun score n'a été trouvé
        board.display("No high scores found.", row=25, color="white")
        return

    # Diviser chaque ligne de score en nom et score séparés par une virgule et supprimer les espaces blancs
    high_scores = [score.strip().split(",") for score in high_scores]
    # Trier les scores par ordre décroissant en fonction du score
    high_scores.sort(key=lambda x: int(x[1]), reverse=True)
    # Sélectionner les 10 meilleurs scores
    top_scores = high_scores[:10]

    # Afficher le titre du tableau des scores élevés
    board.display("                              TOP 10 DES SCORES", row=18, color="#FF00EF")
    # Afficher les 10 meilleurs scores dans le tableau des scores élevés
    for i, (name, score) in enumerate(top_scores):
        board.display(f"                                    {name} - {score}", row=20+i, color="#00e2FF")


def souris(board, event):
    global i, j,grille
    i = event['row']
    j = event['col']
    if i==2 and j == 2:
        board.end()
        launch_new_game()
    if i==2 and j == 1:
        board.end()
        eniseboard(vsize = 4,hsize = 4,cell = 150,grid = True, bgcolor = '#cbbeb5',console=True,info=True,title='2048 - Faguet Deparday',key=GestionClavier,close = endGame,init = startgame)
    if i==2 and j == 3:
        high_score = 0
        save_high_score(high_score)

def menu_keyboard(board, event):
    lettre = event['keysym'].lower()
    if lettre in {'return', 'kp_enter', 'space'}:
        board.end()
        launch_new_game()


## Gestion du Clavier pour le mouvement

# Fonction qui gère les touches du clavier
def GestionClavier(board, event):
    scoreboard()
    global Moves,savetype
    lettre = event['keysym'].lower()

    if lettre == 'up' or lettre == 'z' or lettre == 'w':
        move_up(board)



    if lettre == 'down'or lettre == 's':
        move_down(board)



    if lettre == 'left' or lettre == 'q' or lettre == 'a':
        move_left(board)


    if lettre == 'right'or lettre == 'd':
        move_right(board)


    if lettre=='r':#si r est cliqué
        for i in range(len(grille)):
            for j in range(len(grille[i])):
                grille[i][j]= 0
        saveGame()
        board.end()#quitte la fonction
        eniseboard(vsize = 4,hsize = 4,cell = 150,grid = True, bgcolor = '#cbbeb5',console=True,info=True,title='2048 - Alpha 3',init=initialiser,key=GestionClavier)#relance la fonction

    spawn_random_tile(board)
    check_game_over(board)
    board.display('Score = ',score,color='black')
    update_high_score(score)

    if lettre=='m':
        for i in range(len(grille)):
            for j in range(len(grille)):
                grille[i][j] = 0
        saveGame()
        board.end()
        eniseboard(vsize = 8,hsize = 5,cell = 80,grid = True, bgcolor = 'black',console=True,info = True,title='2048 - Menu',init = Lancement_menu, close = demande,click = souris)


    if lettre == 'l':
        endGame(board)

    if lettre == 'p':
        board.end()




## Placement des 2 cases au début

# Cette fonction génère deux emplacements aléatoires sur le tableau et place une valeur de 2 dans chaque emplacement
def randomint():
    global lab1, lab2, ord1, ord2  # Le mot-clé global permet d'accéder aux variables globales et de les modifier.
    while True:
        lab1, lab2 = randint(0, 3), randint(0, 3)
        ord1, ord2 = randint(0, 3), randint(0, 3)
        if (lab1, ord1) != (lab2, ord2):
            break
    grille[lab1][ord1], grille[lab2][ord2] = 2, 2  # Fixer la valeur des deux emplacements à 2 sur la carte

## Fonctions Scoreboard ( Lecture + High Score)

# Cette fonction calcule le score actuel du jeu et met à jour la variable globale du score
def scoreboard():
    global grille, score, high_score  # Utilisez le mot-clé global pour accéder aux variables globales et les modifier
    score = 2 # Initialiser le score à 2, puisque le joueur commence avec deux tuiles sur le plateau.
    for i in range(len(grille)):
        for j in range(len(grille)):
            score += (grille[i][j])  # Additionnez les valeurs de toutes les tuiles du plateau pour obtenir le score.
    return score

def read_high_score():
    global high_score  # Utilisez le mot-clé global pour accéder à la variable globale et la modifier
    try:
        with open("high_score.txt", "r") as file:  # Ouvre le fichier "high_score.txt" en mode lecture
            high_score = int(file.read())  # Lit le contenu du fichier et le convertit en entier
    except FileNotFoundError:
        high_score = 0  # Si le fichier n'existe pas, le meilleur score est fixé à 0
    return high_score  # Retourne la valeur du meilleur score

def save_high_score(high_score):
    with open("high_score.txt", "w") as file:  # Ouvre le fichier "high_score.txt" en mode écriture
        file.write(str(high_score))  # Convertit le score en chaîne de caractères et l'écrit dans le fichier

def update_high_score(score):
    global high_score  # Utilisez le mot-clé global pour accéder à la variable globale et la modifier
    if score > high_score:  # Si le score actuel est supérieur au meilleur score précédent
        high_score = score  # Mettre à jour le meilleur score avec le score actuel
        save_high_score(high_score)  # Enregistrer le nouveau meilleur score dans le fichier
    return high_score  # Retourne la valeur du meilleur score actualisée


## Classement (Lecture + Affichage + Sauvegarde)

# Cette fonction permet d'enregistrer le nom et le score d'un joueur dans un fichier de classement.
def save_leaderboard(name, score):
    # Ouvrir le fichier en mode "append", afin de pouvoir y ajouter des données sans les écraser.
    with open("leaderboard.txt", "a") as f:
        # Inscrivez le nom et le score sous forme de chaîne de caractères séparée par des virgules sur une nouvelle ligne.
        f.write(f"{name},{score}\n")

# Cette fonction lit le fichier de classement, trie les scores et renvoie les 10 meilleurs joueurs.
def get_leaderboard():
    leaderboard = []  # Créer une liste vide pour stocker le classement
    with open("leaderboard.txt", "r") as f:  # Ouvrir le fichier en mode "lecture
        # Boucle sur chaque ligne du fichier
        for line in f:
            # Diviser la ligne entre le nom et le score par une virgule, et supprimer tout espace blanc.
            name, score = line.strip().split(",")
            #Ajouter le nom et le score en tant que tuple à la liste du classement, le score étant converti en entier.
            leaderboard.append((name, int(score)))
    # Trier la liste du classement par score, dans l'ordre décroissant (le plus haut score en premier)
    leaderboard.sort(key=lambda x: x[1], reverse=True)
    # Ne renvoyer que les 10 premiers joueurs de la liste du classement
    return leaderboard[:10]

# Cette fonction permet d'afficher le classement actuel sur la console
def show_leaderboard():
    # # Appeler la fonction get_leaderboard pour récupérer le classement actuel
    leaderboard = get_leaderboard()
    print("Leaderboard:")
    # # Boucle sur chaque joueur de la liste du classement, avec un index commençant à 1
    for i, (name, score) in enumerate(leaderboard, 1):
        #Imprimer le nom du joueur, son score et sa position dans le classement (indexé à partir de 1)
        print(f"{i}. {name}: {score}")




## Fonctions pour mouvements

def move_up(board):
    global grille
    # Boucle à travers chaque colonne du tableau
    for j in range(len(grille)):
        # Bouclez chaque rangée du tableau (sauf la rangée supérieure).
        for i in range(1, len(grille)):
            # Si la cellule actuelle est vide, passer à la suivante
            if grille[i][j] == 0:
                continue
            # Fixe k à l'indice de la ligne actuelle
            k = i
            # Déplacer la cellule vers le haut aussi loin que possible
            while k > 0 and grille[k - 1][j] == 0:
                grille[k - 1][j], grille[k][j] = grille[k][j], grille[k - 1][j]
                # Mettre à jour les images des cellules qui ont été échangées
                board.setImage(k, j, "")
                board.setImage(k - 1, j, tile_image(grille[k - 1][j]))
                k -= 1
            # S'il y a une cellule correspondante au-dessus, les fusionner
            if k > 0 and grille[k - 1][j] == grille[k][j]:
                grille[k - 1][j] *= 2
                grille[k][j] = 0
                # Mise à jour des images des cellules fusionnées
                board.setImage(k, j, "")
                board.setImage(k - 1, j, tile_image(grille[k - 1][j]))

##

# Par soucis de temps les 3 mouvements ne seront pas traduit car ils ont le meme principe que move_up
def move_down(board):
    global grille
    # Loop through each column of the board
    for j in range(len(grille)):
        # Loop through each row of the board (sauf la rangée inférieure)
        for i in range(len(grille) - 2, -1, -1):
            # If the current cell is empty, move on to the next one
            if grille[i][j] == 0:
                continue
            # Set k to the current row index
            k = i
            # Move the cell down as far as possible
            while k < len(grille) - 1 and grille[k + 1][j] == 0:
                grille[k + 1][j], grille[k][j] = grille[k][j], grille[k + 1][j]
                # Update the images of the cells that were swapped
                board.setImage(k, j, "")
                board.setImage(k + 1, j, tile_image(grille[k + 1][j]))
                k += 1
            # If there is a matching cell below, merge them
            if k < len(grille) - 1 and grille[k + 1][j] == grille[k][j]:
                grille[k + 1][j] *= 2
                grille[k][j] = 0
                # Update the images of the merged cells
                board.setImage(k, j, "")
                board.setImage(k + 1, j, tile_image(grille[k + 1][j]))


def move_left(board):
    # Use the "global" keyword to reference the variable "grille" outside of the function
    global grille
    # Iterate over the rows of the game board
    for i in range(len(grille)):
        # Iterate over the columns of the game board, starting from the second column and going right
        for j in range(1, len(grille)):
            # If the current tile is empty, skip to the next one
            if grille[i][j] == 0:
                continue
            # Set a variable "k" to the current column
            k = j
            # While the current tile can be moved left, do so
            while k > 0 and grille[i][k-1] == 0:
                grille[i][k-1] = grille[i][k]
                grille[i][k] = 0
                # Update the visual representation of the game board
                board.setImage(i, k, "")
                board.setImage(i, k-1, tile_image(grille[i][k-1]))
                k -= 1
            # If the tile to the left can be merged with the current tile, do so
            if k > 0 and grille[i][k-1] == grille[i][k]:
                grille[i][k-1] *= 2
                grille[i][k] = 0
                # Update the visual representation of the game board
                board.setImage(i, k, "")
                board.setImage(i, k-1, tile_image(grille[i][k-1]))


def move_right(board):
    # Use the global keyword to access the global variable 'grille' from within the function
    global grille
    # Loop through each row in the board
    for i in range(len(grille)):
        # Loop through each column in the row from right to left, excluding the last column
        for j in range(len(grille) - 2, -1, -1):
            # If the current tile is empty, continue to the next tile
            if grille[i][j] == 0:
                continue
            # Otherwise, store the current column index in a new variable k
            k = j
            # While the next column is empty and within the board boundaries, shift the tile to the right
            while k < len(grille) - 1 and grille[i][k+1] == 0:
                grille[i][k+1] = grille[i][k]
                grille[i][k] = 0
                # Update the board's image to reflect the movement of the tile
                board.setImage(i, k, "")
                board.setImage(i, k+1, tile_image(grille[i][k+1]))
                k += 1
            # If the next tile has the same value as the current tile, merge them and shift to the right
            if k < len(grille) - 1 and grille[i][k+1] == grille[i][k]:
                grille[i][k+1] *= 2
                grille[i][k] = 0
                # Update the board's image to reflect the merged tile
                board.setImage(i, k, "")
                board.setImage(i, k+1, tile_image(grille[i][k+1]))


## Creation d'une nouvelle case après chaque tour

#La compréhension de la liste [(i, j) for i in range(len(grille)) for j in range(len(grille[i])) if grille[i][j] == 0] crée une nouvelle liste dont chaque tuple contient les indices de ligne et de colonne d'une cellule vide, si la valeur de cette cellule est 0.L'instruction if not empty_cells : vérifie si la liste empty_cells est vide. S'il n'y a pas de cellules vides, la fonction ou le programme peut quitter, retourner ou lever une exception.Dans le cas contraire, le programme sélectionne aléatoirement un tuple dans la liste empty_cells à l'aide de la fonction choice() et attribue les indices de ligne et de colonne à i et j, respectivement.

def spawn_random_tile(board):
    global grille
    # on choisis une cellule aléatoire
    empty_cells = [(i, j) for i in range(len(grille)) for j in range(len(grille[i])) if grille[i][j] == 0]
    if not empty_cells:
        return
    i, j = choice(empty_cells)
    # Ou 2 ou 4 avec 90% de chance d'avoir un 2
    new_tile = 2 if random() < 0.9 else 4
    grille[i][j] = new_tile
    board.setImage(i, j, tile_image(new_tile))
    board.selectOne(i,j,color = 'red')
    board.console('Block crée à la ligne',i+1,'et colonne',j+1,'.Sa valeur est de ',grille[i][j])

## Game Over (Calcul et affichage)

def check_game_over(board):
    global grille,savetype
    # As-t-on des cases vides?
    for row in grille:
        if 0 in row:
            return False
    # Si une cellule est à coté d'une autre de meme valuer alors le jeux peux continuer
    for i in range(len(grille)):
        for j in range(len(grille[0])):
            if (i > 0 and grille[i][j] == grille[i - 1][j]) or \
               (i < len(grille) - 1 and grille[i][j] == grille[i + 1][j]) or \
               (j > 0 and grille[i][j] == grille[i][j - 1]) or \
               (j < len(grille[0]) - 1 and grille[i][j] == grille[i][j + 1]):
                return False
    # Si les parametre plus hauts ne sont pas vérifiés
    for i in range(len(grille)):
        for j in range(len(grille)):
            board.setImage(i, j,"")
            board.setBgBorder(i, j, 0)
            board.setBgColor(i, j, "Black")
            board.unSelectAll()
            board.setImage(1, 1, asset_path("Game over L.png"))
            board.setImage(1, 2, asset_path("Game over R.png"))
            board.console('Votre score finale etait de', score,'Appuyez sur R pour rejouer ou M pour revenir au menu Principal')


 ##Sauvegarde et lecture

def load_image(value):
    if value == 0:
        return None
    return Image.open(tile_image(value))

def saveGame():
    global grille,score
    score = 2
    # ouverture en écriture (w, première lettre de write) d'un fichier
    with open('sauvegarde.csv', 'w', encoding="utf8", newline='') as fichier:
        # on crée un objet writer
        writer = csv.writer(fichier,delimiter=';')
        # on écrit dans le fichier
        writer.writerows(grille)

## Lecture de la sauvegarde

def lectureSauvegarde():
    global grille
    # ouverture en lecture du fichier csv
    with open('sauvegarde.csv', "r", encoding="utf8") as fichier :
        # on crée un objet reader, de type itérateur
        contenu = csv.reader(fichier, delimiter=';')
        # on transforme l'itérateur en liste:
        grille = list(contenu)
        for i in range(len(grille)):
            for j in range(len(grille[0])):
                grille[i][j] = int(grille[i][j])

def startgame(board):
    lectureSauvegarde()
    scoreboard()
    board.display('Score = ',score,color='black')
    board.console('Bienvenue au 2048-Enise. Touchez Z,Q,S,D ou les flèches pour commencer.')
    for i in range(len(grille)):
        for j in range(len(grille[0])):
            if grille[i][j] != 0: # Remets les grilles a 0
                board.setImage(i, j, tile_image(grille[i][j])) # Si la case = 2, on prends 2.png
    initialiser(board)  # on lance


## Fin du jeux

# This function handles the end of the game
def endGame(board):
    global score, high_score  # Variable globales
    saveGame()  # Sauvegarde
    # Compare le score actuel au high score
    if score > high_score:
        high_score = score  # si c'est la cas on remplace
        save_high_score(high_score)  # On enregistre le high score
        name = input("Bravo! Vous avez eu un score digne des meilleurs. Votre Pseudo? ")
        save_leaderboard(name, score)  # on ajoute le nom du joueurm
        board.console(f'New high score: {high_score}')  # Indique le high score
    show_leaderboard()  # montre le classement
    board.end() # ferme le jeux
    eniseboard(vsize = 8,hsize = 5,cell = 80,grid = True, bgcolor = 'black',console=True,info = True,title='2048 - Menu',init = Lancement_menu, close = demande,click = souris)


def demande(board):
    global closeprogram
    print("Etes vous sur de vouloir quitter le Jeux? \n1) Oui \n2) Non ")
    choix = input("Votre choix:")
    if choix.lower() == 'oui':
        board.end()
    else:
        board.end()
        eniseboard(vsize = 8,hsize = 5,cell = 80,grid = False, bgcolor = 'black',console=True,info=True,title='2048 - Menu',key=GestionClavier,init = Lancement_menu , close = demande)

## Ecran de charge

def loading_screen():
    # Créer une fenêtre et une barre de progression
    root = tk.Tk() # Créer une fenêtre Tkinter
    root.title("Chargement...")
    root.geometry("800x500")
    root.configure(bg='black')
    progress = tk.DoubleVar() # Créer une variable pour stocker la progression de la barre
    style = ttk.Style() # Créer un objet de style Tkinter
    style.theme_use('default') # Utiliser le thème par défaut de Tkinter
    style.configure("custom.Horizontal.TProgressbar", foreground='yellow',background='yellow',thickness=15,troughcolor='black')
    progress_bar = ttk.Progressbar(root, variable=progress, maximum=100, length=400, style="custom.Horizontal.TProgressbar")
    progress_bar.pack(pady=10) # Placer la barre de progression dans la fenêtre
    label = tk.Label(root, text="Chargement du 2048. Veuillez patienter", font=("Arial", 25), fg='white', bg='black') # Créer une étiquette pour afficher du texte dans la fenêtre
    label.pack()
    logo = tk.PhotoImage(file=asset_path('2048_logo.png'))
    logo = logo.subsample(5)  # Réduire la taille de l'image
    logo_label = tk.Label(root, image=logo, bg='black') # Créer une étiquette pour afficher l'image dans la fenêtre
    logo_label.pack(pady=10) # Placer l'étiquette dans la fenêtre
    for i in range(101):
        progress.set(i) # Définir la valeur actuelle de la barre de progression
        root.update() # Mettre à jour la fenêtre pour afficher la nouvelle valeur de la barre de progression
        time.sleep(0.05) # Attendre un peu pour ralentir la progression de la barre
    label.place(relx=0.5, rely=0.5, anchor='center')
    label.config(text="C'est à vous de jouer ! ", font=("Arial", 25), fg = '#FFF000')
    progress_bar.destroy() # Détruire la barre de progression
    logo_label.destroy() # Détruire l'étiquette de l'image
    root.update() # Mettre à jour la fenêtre
    time.sleep(1)
    root.destroy()
    launch2048()



# Je lance mon jeux
def launch2048():
    eniseboard(vsize = 8,hsize = 5,cell = 80,grid = True, bgcolor = 'black',console=True,info = True,title='2048 - Menu',init = Lancement_menu, close = demande,click = souris,key = menu_keyboard)


## Code principal
atexit.register(save_high_score) # 2 fonctions pour etre sur de la bonne sauvegarde du score et du jeux
atexit.register(saveGame)
loading_screen()

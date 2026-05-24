## Auteur : Baptiste DEPARDAY (version 2024)
##
##                                                               IMPORTS DES LIBRAIRIES

from guizero import *
import tkinter as tk
from tkinter import ttk , PhotoImage , Button ,Tk, Button, Label
from functools import partial
import time
import random
from PIL import Image as PILImage, ImageTk
from guizero import *
from random import randint,choice, uniform
import tkinter as tk
import os
import math

RESAMPLE_FILTER = getattr(PILImage, "Resampling", PILImage).LANCZOS

##
##                                                               VARIABLES POUR TOUT LES JEUX

active_balls = []  # Liste pour suivre les balles actives
character_size = 50  # Taille du personnage
character_speed = 10  # Vitesse horizontale du personnage
character_jump_speed = 25  # Vitesse verticale lorsque le personnage saute
gravity = 2  # Force de gravité agissant sur le personnage
jump_power = 250  # Puissance du saut du personnage
current_time = 0
fps = 50  # Images par seconde pour le jeu
is_jumping = False  # Indicateur indiquant si le personnage saute
jump_count = 0  # Compteur de sauts du personnage
vertical_speed = 0  # Vitesse verticale du personnage
horizontal_speed = 0  # Vitesse horizontale du personnage
friction = 0.8  # Friction appliquée au mouvement horizontal
speed_increment = 0.001  # Montant par lequel la vitesse de la balle augmente au fil du temps
mh = 3
SCREEN_WIDTH = 300  # Width of the game screen
SCREEN_HEIGHT = 600  # Height of the game screen
BLOCK_SIZE = 20  # Size of each block
progress_value = 0
SHAPES = [
    [[1, 1, 1, 1]],  # I shape
    [[1, 1], [1, 1]],  # O shape
    [[0, 1, 0], [1, 1, 1]],  # T shape
    [[0, 1, 1], [1, 1, 0]],  # Z shape
    [[1, 1, 0], [0, 1, 1]],  # S shape
    [[0, 0, 1], [1, 1, 1]],  # J shape
    [[1, 0, 0], [1, 1, 1]]  # L shape
]
COLORS = ["red", "chartreuse", "darkslategrey", "gold", "orange", "purple", "sienna"]  # Colors for the shapes
score = 0  # Player's score
speed = 250  # Speed of shape movement in milliseconds
game_over = False  # Game over flag
paddle_right = [560, 175]  # Initial right paddle position (x, y)
paddle_size = [10, 50]  # Width, Height
paddle_speed = 10  # Paddle movement speed
key_states = {'z': False, 's': False, 'p': False, 'm': False}  # Key state tracking



##
##                                                                    JEUX TETRIS

def create_grid():
    # Crée une grille de cases vides
    grid = []  # Liste vide pour contenir la grille
    for row in range(SCREEN_HEIGHT // BLOCK_SIZE):  # Parcourir les lignes
        grid.append([])  # Ajouter une liste vide pour chaque ligne
        for col in range(SCREEN_WIDTH // BLOCK_SIZE):  # Parcourir les colonnes
            box = Box(game_area, width=BLOCK_SIZE - 2, height=BLOCK_SIZE - 2, border=True, grid=[col, row])
            box.bg = "white"  # Définir la couleur de la case sur blanc
            grid[row].append(box)  # Ajouter la case à la ligne
    return grid  # Retourner la grille

def create_shape():
    # Crée une forme aléatoire et la positionne en haut au centre de la grille
    shape = random.choice(SHAPES)  # Sélectionne aléatoirement une forme
    color = random.choice(COLORS)  # Sélectionne aléatoirement une couleur
    x = (SCREEN_WIDTH // BLOCK_SIZE) // 2 - len(shape[0]) // 2  # Calcule la position x de départ
    y = -len(shape)  # Définit la position y de départ au-dessus de la grille
    return [shape, color, x, y]  # Retourne les données de la forme

def draw_shape(shape):
    # Dessine la forme sur la grille avec sa couleur
    for row in range(len(shape[0])):  # Parcourir les lignes de la forme
        for col in range(len(shape[0][row])):  # Parcourir les colonnes de la forme
            if shape[0][row][col] == 1:  # Si la case est remplie
                x = shape[2] + col  # Calcule la position x sur la grille
                y = shape[3] + row  # Calcule la position y sur la grille
                if x >= 0 and x < SCREEN_WIDTH // BLOCK_SIZE and y >= 0 and y < SCREEN_HEIGHT // BLOCK_SIZE:
                    grid[y][x].bg = shape[1]  # Définit la couleur de la case avec la couleur de la forme

def erase_shape(shape):
    # Efface la forme de la grille en définissant ses cases sur blanc
    for row in range(len(shape[0])):  # Parcourir les lignes de la forme
        for col in range(len(shape[0][row])):  # Parcourir les colonnes de la forme
            if shape[0][row][col] == 1:  # Si la case est remplie
                x = shape[2] + col  # Calcule la position x sur la grille
                y = shape[3] + row  # Calcule la position y sur la grille
                if x >= 0 and x < SCREEN_WIDTH // BLOCK_SIZE and y >= 0 and y < SCREEN_HEIGHT // BLOCK_SIZE:
                    grid[y][x].bg = "white"  # Définit la couleur de la case sur blanc

def move_shape(shape, dx, dy):
    # Déplace la forme de dx et dy et retourne True si réussi ou False si ce n'est pas possible
    erase_shape(shape)
    shape[2] += dx  # Met à jour la position x
    shape[3] += dy  # Met à jour la position y
    if is_valid(shape):
        draw_shape(shape)
        return True
    shape[2] -= dx  # Annule la mise à jour de la position x
    shape[3] -= dy  # Annule la mise à jour de la position y
    draw_shape(shape)
    return False


def rotate_shape(shape):
    # Fait pivoter la forme dans le sens des aiguilles d'une montre en transposant et inversant sa matrice et retourne True si réussi ou False si ce n'est pas possible
    erase_shape(shape)  # Efface la forme précédente de la grille
    shape[0] = list(zip(*shape[0][::-1]))  # Transpose et inverse la matrice pour la faire pivoter dans le sens des aiguilles d'une montre
    if is_valid(shape):  # Vérifie si la forme pivotée est valide
        draw_shape(shape)  # Dessine la forme pivotée sur la grille
        return True
    else:
        shape[0] = list(zip(*shape[0][::-1]))  # Annule la rotation en transposant et inversant la matrice
        draw_shape(shape)  # Dessine la forme originale sur la grille
        return False

def is_valid(shape):
    # Vérifie si la forme se trouve dans les limites de la grille et ne se superpose à aucune case remplie
    for row in range(len(shape[0])):
        for col in range(len(shape[0][row])):
            if shape[0][row][col] == 1:  # Vérifie si la case est remplie
                x = shape[2] + col  # Calcule la coordonnée x de la case sur la grille
                y = shape[3] + row  # Calcule la coordonnée y de la case sur la grille
                if x < 0 or x >= SCREEN_WIDTH // BLOCK_SIZE or y >= SCREEN_HEIGHT // BLOCK_SIZE:
                    return False  # Retourne False si la case est hors limites
                if y >= 0 and grid[y][x].bg != "white":
                    return False  # Retourne False si la case se superpose à une case remplie
    return True  # Retourne True si la forme est valide


def game_loop():
    # Rendre les variables globales accessibles dans la fonction
    global current_shape, next_shape, game_over
    # Vérifier si le jeu n'est pas terminé
    if not game_over:
        # Essayer de déplacer la forme actuelle vers le bas
        if not move_shape(current_shape, 0, 1):
            # Si le mouvement n'est pas possible, effacer les lignes pleines
            clear_full_rows()
            # Vérifier si la forme actuelle est au-dessus de la grille
            if current_shape[3] < 0:
                # Si c'est le cas, terminer le jeu
                game_over = True
                open_game_over_window()  # Appeler la fonction pour ouvrir la fenêtre "Game Over"
            else:
                # Sinon, créer une nouvelle forme actuelle et une nouvelle forme suivante
                current_shape = next_shape
                next_shape = create_shape()
                draw_shape(current_shape)

def open_game_over_window():
    # Créer une nouvelle fenêtre pour "Game Over"
    game_over_window = Tk()
    game_over_window.title("Game Over")
    game_over_window.configure(bg="black")  # Définir la couleur de fond sur noir
    # Créer le label "Game Over" avec un texte rouge
    game_over_label = Label(game_over_window, text="Game Over", fg="red", bg="black", font=("Arial", 24))
    game_over_label.pack()
    def restart_game():
        game_over_window.destroy()  # Fermer la fenêtre "Game Over"
        start_game()  # Redémarrer le jeu
    restart_button = Button(game_over_window, text="Rejouer", command=restart_game, bg="black", fg="white", font=("Arial", 18))
    restart_button.pack(pady=20)  # Ajouter un espace pour séparer le bouton du label
    window_width = 400
    window_height = 200
    screen_width = game_over_window.winfo_screenwidth()
    screen_height = game_over_window.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    game_over_window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    game_over_window.mainloop()

def clear_full_rows():
    # Rendre la variable globale accessible dans la fonction
    global grid, score
    # Initialiser une liste pour stocker les lignes à effacer
    rows_to_clear = []
    # Parcourir les lignes de la grille à partir du bas
    for row in range(len(grid)-1, -1, -1):
        # Vérifier si toutes les cases de la ligne sont remplies
        if all(box.bg != "white" for box in grid[row]):
            # Si c'est le cas, ajouter la ligne à la liste des lignes à effacer
            rows_to_clear.append(row)
    # Parcourir les lignes à effacer
    for row in rows_to_clear:
        # Effacer toutes les cases de la ligne
        for col in range(len(grid[0])):
            grid[row][col].bg = "white"
        # Décaler toutes les lignes au-dessus vers le bas
        for r in range(row-1, -1, -1):
            for col in range(len(grid[0])):
                grid[r+1][col].bg = grid[r][col].bg
                grid[r][col].bg = "white"
        score = score + 15
        score_text.value = "Score: " + str(score)

def start_game():
    # Démarrer une nouvelle partie en réinitialisant toutes les variables et les widgets
    global score, speed, game_over, grid, current_shape, next_shape
    score = 0
    speed = 950
    game_over = False
    score_text.value = "Score: " + str(score)
    game_over_text.hide()
    for row in grid:
        for box in row:
            box.bg = "white"  # Réinitialiser la couleur de chaque case de la grille en blanc
    current_shape = create_shape()  # Créer une nouvelle forme actuelle
    next_shape = create_shape()  # Créer une nouvelle forme suivante
    draw_shape(current_shape)  # Dessiner la forme actuelle sur la grille
    game_area.cancel(game_loop)  # Annuler la boucle de jeu précédente
    game_area.repeat(speed, game_loop)  # Démarrer une nouvelle boucle de jeu avec la nouvelle vitesse

    # Ajouter des gestionnaires d'événements pour les pressions de touches
    app2.when_key_pressed = handle_key_press

def handle_key_press(event):
    # Gérer les pressions de touches pour déplacer la forme actuelle à gauche ou à droite
    if event.key == "Left":
        move_shape(current_shape, -1, 0)  # Déplacer la forme actuelle à gauche
    elif event.key == "Right":
        move_shape(current_shape, 1, 0)  # Déplacer la forme actuelle à droite
    elif event.key == "Up":
        rotate_shape(current_shape)  # Faire pivoter la forme actuelle

def DessinTetris():
    global app2, game_area, main_area, grid, side_area, score_text, game_over_text, current_shape, next_shape
    # App et widgets
    # Créer la fenêtre de l'application
    app2 = App("Tetris", width=SCREEN_WIDTH + 150, height=SCREEN_HEIGHT)
    app2.bg = "black"
    # Créer la zone principale du jeu
    main_area = Box(app2, layout="grid")

    # Créer la zone de jeu pour la grille
    game_area = Box(main_area, layout="grid", grid=[0, 0], align="top", height="fill")

    # Créer la grille
    grid = create_grid()

    # Créer la zone latérale pour le score et la forme suivante
    side_area = Box(main_area, layout="grid", grid=[2, 0], align="top")

    # Créer le texte du score
    score_text = Text(side_area, text="    Score: " + str(score), size=16, color="white", grid=[0, 0])

    # Créer le texte de fin de partie
    game_over_text = Text(game_area, text="Game Over", size=32, color="red", grid=[2,1])
    game_over_text.hide()
    # Créer la forme actuelle et la forme suivante
    current_shape = create_shape()
    next_shape = create_shape()

    # Dessiner la forme actuelle et la forme suivante
    draw_shape(current_shape)


    # Démarrer la boucle de jeu
    game_area.repeat(speed, game_loop)

    # Associer les touches fléchées gauche et droite à l'application
    app2.tk.bind('<Left>', lambda event: move_shape(current_shape, -1, 0))  # Déplacer la forme actuelle à gauche
    app2.tk.bind('<Right>', lambda event: move_shape(current_shape, 1, 0))  # Déplacer la forme actuelle à droite
    app2.tk.bind('<Up>', lambda event: rotate_shape(current_shape))  # Faire pivoter la forme actuelle

    # Démarrer la boucle d'événements GUI
    app2.display()  # Afficher la fenêtre de l'application et démarrer la boucle d'événements


##
##                                                                       JEUX DE SCIES

# Suivre l'état des touches
keys_pressed = set()  # Ensemble pour stocker les touches actuellement enfoncées

def on_key_press(event):
    global keys_pressed, is_jumping, jump_count
    keys_pressed.add(event.keysym)  # Ajoute la touche enfoncée à l'ensemble
    if event.keysym == "space":
        if not is_jumping:  # Vérifie si le personnage ne saute pas déjà
            is_jumping = True  # Définit is_jumping sur True
            jump_count = jump_power  # Définit jump_count à la puissance du saut
    # Mettre à jour l'image en fonction de la touche enfoncée
    if "Left" in keys_pressed:
        left_arrow_label.config(image=left_arrow_pressed_image)
        left_arrow_label.image = left_arrow_pressed_image
    if "Right" in keys_pressed:
        right_arrow_label.config(image=right_arrow_pressed_image)
        right_arrow_label.image = right_arrow_pressed_image
    if "space" in keys_pressed:
        jump_label.config(image=jump_pressed_image)
        jump_label.image = jump_pressed_image


def on_key_release(event):
    global keys_pressed
    if event.keysym in keys_pressed:
        keys_pressed.remove(event.keysym)
    # Mettre à jour l'image en fonction de la touche relâchée
    if "Left" not in keys_pressed:
        left_arrow_label.config(image=left_arrow_photo)
        left_arrow_label.image = left_arrow_photo
    if "Right" not in keys_pressed:
        right_arrow_label.config(image=right_arrow_photo)
        right_arrow_label.image = right_arrow_photo
    if "space" not in keys_pressed:
        jump_label.config(image=jump_photo)
        jump_label.image = jump_photo

def update():
    global fps, is_jumping, jump_count, vertical_speed, horizontal_speed, friction

    for b in active_balls:
        canvas.move(b['image'], b['dx'], b['dy'])
        x1, y1, x2, y2 = canvas.coords(b['image'])

        # Vérifier les collisions avec les limites du jeu
        if x1 < 0 or x2 > game_box_width:
            b['dx'] = -b['dx']
        if y1 < 0 or y2 > game_box_height:
            b['dy'] = -b['dy']

        # Augmenter la vitesse de la balle au fil du temps
        b['dx'] += speed_increment if b['dx'] > 0 else -speed_increment
        b['dy'] += speed_increment if b['dy'] > 0 else -speed_increment

        # Vérifier les collisions avec le personnage
        detect_collision_with_character(b)

    # Vérifier les collisions entre les cercles
    for i in range(len(active_balls)):
        for j in range(i + 1, len(active_balls)):
            ball1 = active_balls[i]
            ball2 = active_balls[j]
            x1, y1, u1, o1 = canvas.coords(ball1['image'])
            x2, y2, u1, o2 = canvas.coords(ball2['image'])
            # Calculer la distance entre les centres des cercles
            distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

            if distance < 40:  # Ajuster le seuil de collision si nécessaire
                # Les cercles ont collisionné, ajuster leurs vitesses
                ball1['dx'], ball2['dx'] = ball2['dx'], ball1['dx']
                ball1['dy'], ball2['dy'] = ball2['dy'], ball1['dy']

    # Logique de saut du personnage
    if is_jumping:
        canvas.move(character, 0, -character_jump_speed)
        jump_count -= 1
        if jump_count == 0:
            is_jumping = False
            vertical_speed = 0

    # Appliquer la gravité au personnage
    canvas.move(character, 0, vertical_speed)  # Déplacer le personnage verticalement
    vertical_speed += gravity  # Augmenter la vitesse verticale en raison de la gravité
    # Empêcher le personnage de descendre en dessous du niveau du sol
    if canvas.coords(character)[1] + character_size >= game_box_height:
        is_jumping = False  # Définit is_jumping sur False
        vertical_speed = 0  # Réinitialiser la vitesse verticale du personnage
        canvas.move(character, 0, game_box_height - (canvas.coords(character)[1] + character_size))  # Ajuster la position du personnage au niveau du sol
    # Logique de déplacement horizontal du personnage
    if "Right" in keys_pressed and "Left" in keys_pressed:  # Vérifie si les touches gauche et droite sont enfoncées
        horizontal_speed = 0  # Définit la vitesse horizontale à 0
    elif "Right" in keys_pressed:  # Vérifie si la touche droite est enfoncée
        if horizontal_speed < character_speed:  # Vérifie si la vitesse horizontale est inférieure à la vitesse maximale
            horizontal_speed += 1  # Augmente la vitesse horizontale
    elif "Left" in keys_pressed:  # Vérifie si la touche gauche est enfoncée
        if horizontal_speed > -character_speed:  # Vérifie si la vitesse horizontale est supérieure à la vitesse maximale négative
            horizontal_speed -= 1  # Diminue la vitesse horizontale
    else:
        horizontal_speed *= friction  # Applique la friction à la vitesse horizontale
    if 0 < canvas.coords(character)[0] + horizontal_speed < game_box_width - character_size:  # Vérifie si le personnage est dans les limites horizontales
        canvas.move(character, horizontal_speed, 0)  # Déplace le personnage horizontalement
    elif canvas.coords(character)[0] + horizontal_speed <= 0:  # Vérifie si le personnage atteint la limite gauche
        canvas.move(character, -canvas.coords(character)[0], 0)  # Ajuste la position du personnage à la limite gauche
    elif canvas.coords(character)[2] + horizontal_speed >= game_box_width:  # Vérifie si le personnage atteint la limite droite
        canvas.move(character, game_box_width - canvas.coords(character)[2], 0)  # Ajuste la position du personnage à la limite droite
    app.after(1000 // fps, update)  # Planifie l'exécution de la fonction update après un délai spécifique


def detect_collision_with_character(ball):
    global progress_value, mh
    rect_coords = canvas.coords(character)
    rect_x1, rect_y1, rect_x2, rect_y2 = rect_coords
    x1, y1, x2, y2 = canvas.coords(ball['image'])

    if rect_x1 < x2 and rect_x2 > x1 and rect_y1 < y2 and rect_y2 > y1:
        # Rappeler le personnage à sa position d'origine
        canvas.move(character, (game_box_width // 2 - character_size // 2) - rect_x1, game_box_height - character_size - 5 - rect_y1)

        # Réinitialiser les positions de tous les cercles
        for ball in active_balls:
            while True:
                x = random.randint(30, game_box_width - 30)
                y = random.randint(30, 140)

                collision = False
                for other_ball in active_balls:
                    if other_ball != ball and check_collision(x, y, other_ball):
                        collision = True
                        break

                if not collision:
                    break

            canvas.coords(ball['image'], x - 20, y - 20, x + 20, y + 20)
            ball['dx'] = random.choice([-1, 1]) * random.randint(1, 6)
            ball['dy'] = random.choice([-1, 1]) * random.randint(1, 6)

        # Réinitialiser la barre de progression
        progress_value = 0
        progress_bar.set_all("white")
        # Changer la couleur du personnage
        canvas.itemconfig(character, fill="white")

        # Vérifier si le nombre de balles actives est supérieur à 3 et les supprimer si nécessaire
        while len(active_balls) > 3:
            ball_to_remove = active_balls.pop()
            canvas.delete(ball_to_remove['image'])

        # Réinitialiser la variable mh à 3
        mh = 3

def check_collision(x, y, other_ball):
    other_x1, other_y1, other_x2, other_y2 = canvas.coords(other_ball['image'])
    return x - 20 < other_x2 and x + 20 > other_x1 and y - 20 < other_y2 and y + 20 > other_y1


# Reset the positions of all circles
for ball in active_balls:
    x = randint(30, game_box_width - 30)  # Random x coordinate for the ball
    y = randint(30, 140)  # Random y coordinate at the top of the game box
    canvas.coords(ball['image'], x - 20, y - 20, x + 20, y + 20)  # Update the ball's position on the canvas
    ball['dx'] = randint(1, 6) * (-1 if randint(0, 1) == 0 else 1)  # Random horizontal velocity for the ball
    ball['dy'] = randint(1, 6) * (-1 if randint(0, 1) == 0 else 1)  # Random vertical velocity for the ball

def Dessin():
    global app , background_box , game_box_width , game_box_height , game_box_y , game_box_x , canvas, drawing , button_box , left_arrow_photo , right_arrow_photo , jump_image , left_arrow_label , right_arrow_label , jump_label , bg_photo , character_x , character_y , progress_bar , character , jump_photo , right_arrow_pressed_image , left_arrow_pressed_image , jump_pressed_image

    app = App("There might be Saws", width=500, height=750)  # Create the game window
    background_box = Box(app, width="fill", height="fill", align="top", border=False)  # Create a box for the background
    background_box.bg = "#ffdbcc"  # Set the background color of the box

    game_box_width = 400  # Width of the game box
    game_box_height = 500  # Height of the game box
    game_box_x = (app.width - game_box_width) / 2  # X position of the game box
    game_box_y = 50  # Y position of the game box

    game_box = Box(background_box, width=game_box_width, height=game_box_height, align="top", border=True)  # Create a box for the game
    game_box.tk.config(bd=5, relief='solid')  # Configure the appearance of the game box
    game_box.tk.place(x=game_box_x, y=game_box_y)  # Position the game box within the background box

    drawing = Drawing(game_box, width=game_box_width, height=game_box_height)  # Create a drawing widget within the game box
    canvas = drawing.tk  # Get the canvas of the drawing widget

    button_box = Box(background_box, width=game_box_width, height=150, align="top", border=False)
    button_box.tk.place(x=game_box_x, y=game_box_y + game_box_height + 10)

    # Charger les images
    left_arrow_image = PILImage.open("left_arrow.jpeg")
    right_arrow_image = PILImage.open("right_arrow.jpeg")
    jump_image = PILImage.open("circle.jpeg")

    # Redimensionner les images si nécessaire
    image_size = (130, 130)
    left_arrow_image = left_arrow_image.resize(image_size)
    right_arrow_image = right_arrow_image.resize(image_size)
    jump_image = jump_image.resize(image_size)

    # Convertir les images en objets PhotoImage
    left_arrow_photo = ImageTk.PhotoImage(left_arrow_image)
    right_arrow_photo = ImageTk.PhotoImage(right_arrow_image)
    jump_photo = ImageTk.PhotoImage(jump_image)

    # Créer des étiquettes pour afficher les images
    left_arrow_label = tk.Label(button_box.tk, image=left_arrow_photo, bg=button_box.bg, highlightthickness=0, bd=0)
    right_arrow_label = tk.Label(button_box.tk, image=right_arrow_photo, bg=button_box.bg, highlightthickness=0, bd=0)
    jump_label = tk.Label(button_box.tk, image=jump_photo, bg=button_box.bg, highlightthickness=0, bd=0)


    # Définir les images enfoncées
    left_arrow_pressed_image = ImageTk.PhotoImage(PILImage.open("left_arrow_pressed.jpeg").resize(image_size))
    right_arrow_pressed_image = ImageTk.PhotoImage(PILImage.open("right_arrow_pressed.jpeg").resize(image_size))
    jump_pressed_image = ImageTk.PhotoImage(PILImage.open("circle_pressed.jpeg").resize(image_size))

    # Définir l'arrière-plan comme une image GIF
    current_dir = os.path.dirname(os.path.abspath(__file__))  # Obtenir le répertoire actuel où se trouve le script
    background_file = os.path.join(current_dir, "background.gif")  # Spécifier le chemin d'accès au fichier d'image d'arrière-plan

    bg_image = PILImage.open(background_file)  # Ouvrir l'image d'arrière-plan
    bg_image = bg_image.resize((game_box_width, game_box_height))  # Redimensionner l'image d'arrière-plan
    background_resized_file = os.path.join(current_dir, "background_resized.gif")  # Spécifier le chemin d'accès pour l'image d'arrière-plan redimensionnée
    bg_image.save(background_resized_file)  # Enregistrer l'image d'arrière-plan redimensionnée

    bg_photo = ImageTk.PhotoImage(file=background_resized_file)  # Créer un PhotoImage à partir de l'image d'arrière-plan redimensionnée
    canvas.create_image(0, 0, anchor='nw', image=bg_photo)  # Créer l'image d'arrière-plan sur le canevas


    # Ajouter les étiquettes dans la boîte de boutons
    left_arrow_label.pack(side="left")
    right_arrow_label.pack(side="left")
    jump_label.pack(side="right")

    # Créer le personnage
    character_x = game_box_width // 2 - character_size // 2  # Calculer la position x initiale du personnage
    character_y = game_box_height - character_size  # Calculer la position y initiale du personnage
    character = canvas.create_rectangle(character_x, character_y, character_x + character_size, character_y + character_size, fill='white')  # Créer le rectangle du personnage sur le canevas

    progress_bar = Waffle(app, width=10, height=1, bg = "#ffdbcc")
    # Associer les événements du clavier
    app.tk.bind("<KeyPress>", on_key_press)  # Associer l'événement de pression de touche à la fonction on_key_press
    app.tk.bind("<KeyRelease>", on_key_release)  # Associer l'événement de relâchement de touche à la fonction on_key_release
    update()  # Démarrer la boucle de mise à jour du jeu
    start_time = time.time()
    update_progress_bar()
    ballcreationtime()
    app.display()

# Fonction pour mettre à jour la barre de progression
def update_progress_bar():
    global progress_value, mh
    # Vérifier si la barre de progression est pleine
    if progress_value == progress_bar.width:
        # Réinitialiser la valeur de progression et la barre de progression
        progress_value = 0
        progress_bar.set_all("white")
        colors = ["red", "green", "blue", "yellow", "orange", "purple"]
        canvas.itemconfig(character, fill=random.choice(colors))
        mh = 1
        ballcreationtime() #Apres 10s ajouter une balle et changer la couleur du perso
    else:
        # Remplir le carré suivant dans la barre de progression
        progress_bar.set_pixel(progress_value, 0, "green")
        progress_value += 1
    # Programer l'exécution de la fonction à nouveau après 1 seconde
    app.after(1000, update_progress_bar)

def createBall(x, y):
    # Créer une balle aux coordonnées spécifiées
    while True:
        new_ball = canvas.create_oval(x - 18, y - 18, x + 18, y + 18, fill='black')
        collision = False

        for ball in active_balls:
            if canvas.coords(new_ball) == canvas.coords(ball['image']):
                collision = True
                break

        if not collision:
            break
        else:
            canvas.delete(new_ball)
            x = randint(30, game_box_width - 30)
            y = randint(30, game_box_height - 30)

    return new_ball

def ballcreationtime():
    global game_box_height,game_box_width,mh
    for i in range(mh):  # Créer n balles
        ball = {}  # Dictionnaire pour stocker les propriétés de la balle
        x = randint(30, game_box_width - 30)  # Coordonnée x aléatoire pour la balle
        y = randint(30, game_box_height - 30)  # Coordonnée y aléatoire pour la balle
        ball['image'] = createBall(x, y)  # Créer la balle sur le canevas et stocker son ID
        ball['dx'] = randint(1, 6) * (-1 if randint(0, 1) == 0 else 1)  # Vitesse horizontale aléatoire pour la balle
        ball['dy'] = randint(1, 6) * (-1 if randint(0, 1) == 0 else 1)  # Vitesse verticale aléatoire pour la balle
        active_balls.append(ball)  # Ajouter la balle à la liste des balles actives


##
## Ecran de la librairie de Jeux , choix des jeux

def MainM():
    global root
    root = Tk()
    root.geometry("450x350")
    root.title("Game Library 2.0")
    root.configure(bg="black")
    # Tetris
    tetris_image = PILImage.open("Tetris Logo.png")
    tetris_image = tetris_image.resize((150, 220), RESAMPLE_FILTER)
    tetris_image = ImageTk.PhotoImage(tetris_image)
    buttonTetris = Button(root, image=tetris_image, width=150, height=220, command=launch_tetris)
    buttonTetris.grid(row=0, column=0, padx=(50, 10), pady=(50, 0), sticky="e")
    # Chainsaw
    chainsaw_image = PILImage.open("Blades Logo.png")
    chainsaw_image = chainsaw_image.resize((150, 220), RESAMPLE_FILTER)
    chainsaw_image = ImageTk.PhotoImage(chainsaw_image)
    buttonChainsaw = Button(root, image=chainsaw_image, width=150, height=220, command=launch_chainsaw)
    buttonChainsaw.grid(row=0, column=1, padx=(10, 50), pady=(50, 0), sticky="w")
    root.mainloop()

def launch_tetris():
    global root
    root.destroy()
    DessinTetris()
    MainM()

def launch_chainsaw():
    global root
    root.destroy()
    Dessin()
    MainM()

MainM()

##
##                                      FIN

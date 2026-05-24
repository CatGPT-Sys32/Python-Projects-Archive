import guizero  # Importation de la bibliothèque guizero pour créer l'interface graphique
from random import choice, uniform  # Importation de fonctions pour générer des valeurs aléatoires
import math  # Importation de la bibliothèque mathématique
from tkinter import Tk, Label, Button
from PIL import Image as PILImage
from PIL import ImageTk

# Initialisation de la position et du mouvement de la balle et des raquettes
ball_position = [300.0, 200.0]  # Position initiale (x, y) de la balle
ball_velocity = [uniform(-5, 5), uniform(-5, 5)]  # Vitesse initiale de la balle (x, y)
paddle_left = [30, 175]  # Position initiale (x, y) de la raquette gauche
paddle_right = [560, 175]  # Position initiale (x, y) de la raquette droite
paddle_size = [10, 50]  # Taille des raquettes (largeur, hauteur)
paddle_speed = 10  # Vitesse de déplacement des raquettes
key_states = {
    "left_up": False,
    "left_down": False,
    "right_up": False,
    "right_down": False,
}  # Suivi de l'état des touches du clavier
KEY_ACTIONS = {
    "w": "left_up",
    "z": "left_up",
    "s": "left_down",
    "up": "right_up",
    "down": "right_down",
}

# Initialisation des scores
score_left = 0
score_right = 0

def draw_game_elements():
    canvas.clear()  # Efface le contenu du canvas
    # Dessine la balle
    canvas.oval(ball_position[0], ball_position[1], ball_position[0] + 10, ball_position[1] + 10, color="white")
    # Dessine la raquette gauche
    canvas.rectangle(paddle_left[0], paddle_left[1], paddle_left[0] + paddle_size[0], paddle_left[1] + paddle_size[1], color="white")
    # Dessine la raquette droite
    canvas.rectangle(paddle_right[0], paddle_right[1], paddle_right[0] + paddle_size[0], paddle_right[1] + paddle_size[1], color="white")
    # Affiche les scores
    canvas.text(200, 20, f"{score_left}", color="white", size=30)
    canvas.text(400, 20, f"{score_right}", color="white", size=30)

def reset_ball_improved():
    global ball_position, ball_velocity, paddle_left, paddle_right, game_paused
    angle = uniform(0.3 * math.pi, 0.45 * math.pi)
    speed = uniform(5, 9)
    ball_velocity_x = speed * math.cos(angle)
    ball_velocity_y = speed * math.sin(angle)
    ball_velocity_x *= choice([-1, 1])  # Direction aléatoire en x
    ball_velocity_y *= choice([-1, 1])  # Direction aléatoire en y
    ball_position = [300.0, 200.0]  # Réinitialise la position de la balle
    ball_velocity = [ball_velocity_x, ball_velocity_y]  # Réinitialise la vitesse de la balle
    paddle_left[1] = 175  # Réinitialise la position de la raquette gauche
    paddle_right[1] = 175  # Réinitialise la position de la raquette droite
    game_paused = True  # Met le jeu en pause

def move_ball():
    global ball_position, ball_velocity, score_left, score_right
    ball_position[0] += ball_velocity[0]  # Met à jour la position x de la balle
    ball_position[1] += ball_velocity[1]  # Met à jour la position y de la balle
    if ball_position[1] <= 0 or ball_position[1] >= 390:
        ball_velocity[1] = -ball_velocity[1]  # Inverse la vitesse en y
    check_paddle_collision()
    if ball_position[0] <= 0:
        score_right += 1  # Ajoute un point au joueur de droite
        reset_ball_improved()  # Réinitialise la balle en cas de score
    elif ball_position[0] >= 590:
        score_left += 1  # Ajoute un point au joueur de gauche
        reset_ball_improved()  # Réinitialise la balle en cas de score

def check_paddle_collision():
    global ball_velocity, ball_position
    if (paddle_left[0] <= ball_position[0] <= paddle_left[0] + paddle_size[0] and
        paddle_left[1] <= ball_position[1] <= paddle_left[1] + paddle_size[1]):
        ball_velocity[0] = -ball_velocity[0]  # Inverse la vitesse en x
        ball_position[0] = paddle_left[0] + paddle_size[0]  # Repositionne la balle pour éviter l'accrochage
    elif (paddle_right[0] <= ball_position[0] + 10 <= paddle_right[0] + paddle_size[0] and
          paddle_right[1] <= ball_position[1] <= paddle_right[1] + paddle_size[1]):
        ball_velocity[0] = -ball_velocity[0]  # Inverse la vitesse en x
        ball_position[0] = paddle_right[0] - 10  # Repositionne la balle pour éviter l'accrochage

def move_paddles():
    global paddle_left, paddle_right
    if key_states["left_up"] and paddle_left[1] > 0:
        paddle_left[1] -= paddle_speed
    if key_states["left_down"] and paddle_left[1] < 350:
        paddle_left[1] += paddle_speed
    if key_states["right_up"] and paddle_right[1] > 0:
        paddle_right[1] -= paddle_speed
    if key_states["right_down"] and paddle_right[1] < 350:
        paddle_right[1] += paddle_speed

def key_action(event):
    key = getattr(event, "key", None) or getattr(event, "keysym", "")
    return KEY_ACTIONS.get(key.lower())

def key_pressed(event):
    global game_paused, key_states
    action = key_action(event)
    if action:
        key_states[action] = True  # Enregistre l'état de la touche comme appuyée
    if game_paused:
        game_paused = False  # Débloque le jeu lorsqu'une touche est appuyée après une réinitialisation

def key_released(event):
    global key_states
    action = key_action(event)
    if action:
        key_states[action] = False  # Enregistre l'état de la touche comme relâchée

def update_game():
    if not game_paused:
        move_ball()  # Déplace la balle
        move_paddles()  # Déplace les raquettes
        draw_game_elements()  # Redessine les éléments du jeu

def launch_pong():
    global app, canvas, game_paused
    app = guizero.App(title="Pong Game", width=600, height=400, bg="black")
    canvas = guizero.Drawing(app, width=600, height=400)  # Création d'un canvas pour dessiner
    app.when_key_pressed = key_pressed  # Associe la fonction key_pressed à l'événement de touche appuyée
    app.when_key_released = key_released  # Associe la fonction key_released à l'événement de touche relâchée
    app.tk.bind_all("<KeyPress>", key_pressed)
    app.tk.bind_all("<KeyRelease>", key_released)
    game_paused = False  # Initialisation de l'état de pause du jeu
    app.repeat(16, update_game)  # Met à jour le jeu toutes les 16 millisecondes pour un mouvement fluide
    app.focus()
    app.display()  # Affiche l'application


if __name__ == "__main__":
    launch_pong()

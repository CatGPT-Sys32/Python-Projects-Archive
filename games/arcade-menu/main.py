##
##                                                                              Code Baptiste Deparday
##
## GUI launcher note:
## The graphical menu in this file was added with Codex assistance.
## The archived games themselves were made before GPT assistance.

##                                                                              Import des Librairies

from guizero import App, Box, PushButton, Text
import guizero
from random import choice, uniform
import math
from tkinter import Tk, Label, Button
from PIL import Image as PILImage
from PIL import ImageTk
from guizero import App, Drawing
from random import randint  # Importation de la fonction randint pour générer des nombres aléatoires
import time  # Importation du module time pour la gestion du temps
import winsound  # Pour les effets sonores sous Windows

##                                                                              Variables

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

##                                                                              TicTacToe

def check_winner():
    # Vérifie les lignes pour un gagnant
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
    # Vérifie les colonnes pour un gagnant
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    # Vérifie la diagonale principale pour un gagnant
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    # Vérifie la diagonale secondaire pour un gagnant
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[1][1]
    return None  # Pas de gagnant

def on_button_pressed(x, y):
    global game_over, current_player
    # Si la case est vide et le jeu n'est pas terminé
    if board[x][y] == "" and not game_over:
        # Met à jour la case avec le symbole du joueur courant
        board[x][y] = "X" if current_player[0] == "X" else "O"
        buttons[x][y].text = current_player[0]
        buttons[x][y].disable()  # Désactive le bouton
        winner = check_winner()  # Vérifie s'il y a un gagnant
        if winner:
            message.value = f"{winner} à gagné!"  # Affiche le gagnant
            game_over = True  # Termine le jeu
        elif all(cell != "" for row in board for cell in row):
            message.value = "Egalité"  # Affiche un match nul
            game_over = True  # Termine le jeu
        else:
            # Change de joueur pour le tour suivant
            current_player[0] = "O" if current_player[0] == "X" else "X"
            message.value = f"C'est {current_player[0]} de jouer"  # Affiche le tour du joueur courant

def reset_game():
    global game_over, current_player
    # Réinitialise toutes les cases et réactive les boutons
    for x in range(3):
        for y in range(3):
            board[x][y] = ""
            buttons[x][y].enable()
            buttons[x][y].text = ""
    game_over = False  # Réinitialise l'état du jeu
    current_player = ["X"]  # Le joueur "X" commence
    message.value = f"C'est à {current_player[0]} de jouer"  # Affiche le tour du joueur "X"

def setup_game():
    global board, buttons, game_over, current_player
    # Initialisation du plateau de jeu et des boutons
    board = [["" for _ in range(3)] for _ in range(3)]
    buttons = [[None for _ in range(3)] for _ in range(3)]
    game_over = False  # Le jeu n'est pas terminé
    current_player = ["X"]  # Le joueur "X" commence
    message.value = f"C'est à {current_player[0]} de jouer"  # Affiche le tour du joueur "X"
    # Création des boutons pour chaque case du plateau
    for x in range(3):
        for y in range(3):
            buttons[x][y] = PushButton(board_box, text="", grid=[x, y], width=10, height=3, padx=10, pady=10, command=lambda x=x, y=y: on_button_pressed(x, y))
            buttons[x][y].text_size = 28
    # Création du bouton de réinitialisation
    reset_button = PushButton(app, text="Redemmarer", command=reset_game, width=10, height=2)
    reset_button.text_size = 14

##                                                                              Pong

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

def update_gamePong():
    if not game_paused:
        move_ball()  # Déplace la balle
        move_paddles()  # Déplace les raquettes
        draw_game_elements()  # Redessine les éléments du jeu


##                                                                              Flappy Bird

def launch_flappy():
    # Création de la fenêtre de jeu
    app = App("Flappy Bird", width=300, height=500, layout="auto", bg='cyan')
    game_space = Drawing(app, width=300, height=500)  # Création de la zone de dessin pour le jeu

    # Configuration de l'oiseau
    bird_x, bird_y = 150, 250  # Position initiale de l'oiseau
    bird_width, bird_height = 30, 30  # Taille de l'oiseau
    bird_color = "orange"  # Couleur de l'oiseau
    bird_velocity = 0  # Vitesse initiale de l'oiseau

    # Gravité et force du battement d'ailes ajustées
    gravity = 1.5  # Gravité qui affecte l'oiseau
    flap_strength = -12  # Force du battement d'ailes

    # Configuration des obstacles
    obstacles = []  # Liste des obstacles
    obstacle_frequency = 1500  # Fréquence des obstacles en millisecondes
    last_obstacle_time = time.time()  # Temps de création du dernier obstacle

    # État du jeu
    game_over = False  # Indicateur de fin de jeu
    game_started = False  # Indicateur de début de jeu
    pause = False  # Indicateur de pause

    # Configuration du score
    score = 0  # Score actuel
    high_score = 0  # Meilleur score

    def reset_game():
        nonlocal bird_y, bird_velocity, obstacles, game_over, game_started, score
        bird_y = 250  # Réinitialise la position de l'oiseau
        bird_velocity = 0  # Réinitialise la vitesse de l'oiseau
        obstacles.clear()  # Vide la liste des obstacles
        game_over = False  # Réinitialise l'état de fin de jeu
        game_started = False  # Réinitialise l'état de début de jeu
        score = 0  # Réinitialise le score

    def check_collision():
        nonlocal game_over, high_score
        # Vérifie les collisions avec les obstacles
        for obstacle in obstacles:
            if (obstacle["upper"]["x"] <= bird_x <= obstacle["upper"]["x"] + obstacle["upper"]["width"] or
                obstacle["upper"]["x"] <= bird_x + bird_width <= obstacle["upper"]["x"] + obstacle["upper"]["width"]):
                if bird_y <= obstacle["upper"]["height"] or bird_y + bird_height >= obstacle["lower"]["y"]:
                    game_over = True  # Marque la fin du jeu
                    winsound.PlaySound("game_over.wav", winsound.SND_ASYNC)  # Joue un son de fin de jeu
                    if score > high_score:
                        high_score = score  # Met à jour le meilleur score
                    return True

        # Vérifie les collisions avec les limites de l'écran
        if bird_y + bird_height >= 500 or bird_y <= 0:
            game_over = True  # Marque la fin du jeu
            winsound.PlaySound("game_over.wav", winsound.SND_ASYNC)  # Joue un son de fin de jeu
            if score > high_score:
                high_score = score  # Met à jour le meilleur score
            return True

        return False  # Pas de collision

    def update_bird():
        nonlocal bird_y, bird_velocity
        if game_started:
            bird_velocity += gravity  # Applique la gravité à la vitesse de l'oiseau
            bird_y += bird_velocity  # Met à jour la position de l'oiseau
            bird_y = max(0, min(bird_y, 470))  # Contrainte la position de l'oiseau dans les limites de l'écran
        game_space.clear()  # Efface la zone de dessin
        draw_obstacles()  # Dessine les obstacles
        game_space.rectangle(bird_x, bird_y, bird_x + bird_width, bird_y + bird_height, color=bird_color)  # Dessine l'oiseau
        game_space.text(10, 10, text=f"Score: {score}", size=12, color="black")  # Affiche le score
        game_space.text(150, 10, text=f"Meilleur Score: {high_score}", size=12, color="black")  # Affiche le meilleur score

    def flap():
        nonlocal bird_velocity, game_over, game_started, pause
        if pause:
            pause = False  # Désactive la pause
        elif game_over:
            reset_game()  # Réinitialise le jeu en cas de fin de jeu
        else:
            game_started = True  # Démarre le jeu
            bird_velocity = flap_strength  # Applique la force du battement d'ailes
            winsound.PlaySound("flap.wav", winsound.SND_ASYNC)  # Joue un son de battement d'ailes

    def create_obstacle():
        nonlocal last_obstacle_time
        if time.time() - last_obstacle_time > obstacle_frequency / 1000 and game_started:
            obstacle_x = 300  # Position initiale de l'obstacle en x
            obstacle_width = 40  # Largeur de l'obstacle
            gap_height = 120  # Hauteur de l'espace entre les obstacles
            upper_obstacle_height = randint(100, 300)  # Hauteur aléatoire de l'obstacle supérieur
            lower_obstacle_height = 500 - (upper_obstacle_height + gap_height)  # Hauteur de l'obstacle inférieur
            obstacles.append({
                "upper": {"x": obstacle_x, "y": 0, "width": obstacle_width, "height": upper_obstacle_height},
                "lower": {"x": obstacle_x, "y": upper_obstacle_height + gap_height, "width": obstacle_width, "height": lower_obstacle_height}
            })
            last_obstacle_time = time.time()  # Met à jour le temps du dernier obstacle

    def move_obstacles():
        nonlocal obstacles, score
        for obstacle in obstacles:
            obstacle["upper"]["x"] -= 5  # Déplace l'obstacle vers la gauche
            obstacle["lower"]["x"] -= 5  # Déplace l'obstacle vers la gauche
        obstacles = [ob for ob in obstacles if ob["upper"]["x"] > -15]  # Supprime les obstacles hors de l'écran
        for obstacle in obstacles:
            if obstacle["upper"]["x"] == bird_x:
                score += 1  # Augmente le score si l'obstacle est passé
                winsound.PlaySound("score.wav", winsound.SND_ASYNC)  # Joue un son de score

    def draw_obstacles():
        for obstacle in obstacles:
            # Dessine l'obstacle supérieur
            game_space.rectangle(obstacle["upper"]["x"], obstacle["upper"]["y"],
                                obstacle["upper"]["x"] + obstacle["upper"]["width"],
                                obstacle["upper"]["y"] + obstacle["upper"]["height"], color="light green")
            # Dessine l'obstacle inférieur
            game_space.rectangle(obstacle["lower"]["x"], obstacle["lower"]["y"],
                                obstacle["lower"]["x"] + obstacle["lower"]["width"],
                                obstacle["lower"]["y"] + obstacle["lower"]["height"], color="light green")

    def start_screen():
        game_space.clear()  # Efface la zone de dessin
        game_space.rectangle(0, 0, 300, 500, color="black")  # Dessine un fond noir
        game_space.text(50, 200, text="Flappy Bird", size=30, color="red")  # Affiche le titre du jeu
        game_space.text(110, 300, text="Start?", size=20, color="white")  # Affiche le texte "Start?"

    def game_over_screen():
        game_space.clear()  # Efface la zone de dessin
        game_space.rectangle(0, 0, 300, 500, color="black")  # Dessine un fond noir
        game_space.text(75, 200, text="Game Over", size=22, color="white")  # Affiche "Game Over"
        game_space.text(60, 250, text="Recommancer?", size=20, color="white")  # Affiche "Recommencer?"

    def game_loop():
        nonlocal pause
        if pause:
            return  # Arrête la boucle de jeu si en pause
        if not game_started:
            start_screen()  # Affiche l'écran de démarrage si le jeu n'a pas commencé
        elif not game_over:
            update_bird()  # Met à jour l'oiseau
            move_obstacles()  # Déplace les obstacles
            create_obstacle()  # Crée de nouveaux obstacles
            if check_collision():
                game_over_screen()  # Affiche l'écran de fin de jeu en cas de collision
        else:
            game_over_screen()  # Affiche l'écran de fin de jeu

    def toggle_pause():
        nonlocal pause
        pause = not pause  # Alterne l'état de pause

    app.when_key_pressed = toggle_pause  # Pressez une touche pour mettre en pause/reprendre
    game_space.when_clicked = flap  # Clique pour faire battre les ailes de l'oiseau
    app.repeat(30, game_loop)  # Répète la boucle de jeu toutes les 30 millisecondes

    app.display()  # Affiche l'application

##                                                                              Launch Codes


def launch_menu_flappy():
    launch_flappy()

def launch_tic_tac_toe():
    global app, board_box, message
    # Initialisation de l'application guizero
    app = App(title="Tic-Tac-Toe", width=800, height=800)
    board_box = Box(app, layout="grid")  # Boîte pour contenir le plateau de jeu
    message = Text(app, text="", size=16)  # Texte pour afficher les messages de jeu
    setup_game()  # Initialisation du jeu
    app.display()  # Affichage de l'application

def launch_pong():
    global app, canvas, game_paused
    app = guizero.App(title="Pong Game", width=600, height=400, bg="black")
    canvas = guizero.Drawing(app, width=600, height=400)  # Création d'un canvas pour dessiner
    app.when_key_pressed = key_pressed  # Associe la fonction key_pressed à l'événement de touche appuyée
    app.when_key_released = key_released  # Associe la fonction key_released à l'événement de touche relâchée
    app.tk.bind_all("<KeyPress>", key_pressed)
    app.tk.bind_all("<KeyRelease>", key_released)
    game_paused = False  # Initialisation de l'état de pause du jeu
    app.repeat(16, update_gamePong)  # Met à jour le jeu toutes les 16 millisecondes pour un mouvement fluide
    app.focus()
    app.display()  # Affiche l'application

##                                                                              Main Menu

def launch_selected_game(choice, root):
    root.selected_game = choice
    root.destroy()

def menu():
    root = Tk()
    root.title("Arcade - Enise")
    root.geometry("420x360")
    root.configure(bg="#161616")
    root.resizable(False, False)
    root.selected_game = None

    title = Label(root, text="Arcade - Enise", font=("Arial", 24, "bold"), bg="#161616", fg="white")
    title.pack(pady=(28, 4))

    subtitle = Label(root, text="Choisissez un jeu", font=("Arial", 12), bg="#161616", fg="#cfcfcf")
    subtitle.pack(pady=(0, 24))

    button_options = {
        "font": ("Arial", 15, "bold"),
        "width": 22,
        "height": 2,
        "bg": "#f2f2f2",
        "fg": "#111111",
        "activebackground": "#d8e8ff",
        "activeforeground": "#111111",
        "relief": "flat",
        "cursor": "hand2",
    }

    Button(root, text="Pong", command=lambda: launch_selected_game("pong", root), **button_options).pack(pady=7)
    Button(root, text="Morpion / Tic-Tac-Toe", command=lambda: launch_selected_game("morpion", root), **button_options).pack(pady=7)
    Button(root, text="Flappy Bird", command=lambda: launch_selected_game("flappy", root), **button_options).pack(pady=7)

    quit_button = Button(
        root,
        text="Quitter",
        command=root.destroy,
        font=("Arial", 11),
        width=12,
        bg="#2c2c2c",
        fg="white",
        activebackground="#444444",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
    )
    quit_button.pack(pady=(22, 0))

    root.mainloop()
    return root.selected_game

def main():
    while True:
        jeu = menu()
        if jeu is None:
            break

        if jeu == "pong":
            launch_pong()
        elif jeu == "morpion":
            launch_tic_tac_toe()
        elif jeu == "flappy":
            launch_menu_flappy()

if __name__ == "__main__":
    main()

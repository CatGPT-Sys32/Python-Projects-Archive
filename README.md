# Python Projects Archive

This repository contains first-year Python projects copied from a downloaded OneDrive export and cleaned into a GitHub-friendly structure.

AI was used to fix one GUI launcher and to write this repository README. The project code and games themselves are otherwise entirely hand-written, pre-GPT code.

## 1. Content

### Data and Console Programs

| Program | Location | Description |
| --- | --- | --- |
| COVID vaccination analysis | `data-analysis/covid-vaccination-analysis/` | Tkinter/data-analysis project using CSV datasets, graphs, and simple ML/data exploration. |
| TD1 basics | `data-analysis/td1-basics/` | Console menu with math utilities and small exercises, including integrals, roots, volleyball trajectory, quiz, birthdays, and dice game. |

### Games

| Game | Location | How to Play |
| --- | --- | --- |
| 2048 | `games/2048/` | Start from the menu with Play, Enter, or Space. Move tiles with arrow keys, `ZQSD`, or `WASD`. `R` restarts, `M` returns to menu, `L` saves, `P` quits. |
| Arcade menu | `games/arcade-menu/` | GUI launcher for Pong, Morpion/Tic-Tac-Toe, and Flappy Bird. The launcher GUI was fixed with AI assistance; the games were not. |
| Arcade Pong | `games/arcade-menu/` | Open from Arcade menu. Left paddle uses `W/S` or `Z/S`; right paddle uses Up/Down arrow keys. |
| Morpion / Tic-Tac-Toe | `games/arcade-menu/` | Open from Arcade menu. Click an empty square to place the current player mark. Use the restart button to reset. |
| Flappy Bird | `games/arcade-menu/` | Open from Arcade menu. Click inside the game area to start/flap/restart. Press any key to pause or resume. |
| Standalone Pong | `games/pong/` | Left paddle uses `W/S` or `Z/S`; right paddle uses Up/Down arrow keys. |
| Tetris | `games/tetris-sawblades/` | Open from the Tetris/Sawblades menu. Left/Right arrows move the piece; Up arrow rotates it. |
| There Might Be Saws | `games/tetris-sawblades/` | Open from the Tetris/Sawblades menu. Left/Right arrows move the character; Space jumps. |

## 2. Project Layout

```text
data-analysis/
  covid-vaccination-analysis/
  td1-basics/

games/
  2048/
  arcade-menu/
  pong/
  tetris-sawblades/

scripts/
  check_projects.py
  run_project.py
  setup_local_env.sh
```

## 3. Running the Code

Create and activate the local environment:

```bash
bash scripts/setup_local_env.sh
source .venv/bin/activate
```

List available launcher IDs:

```bash
python3 scripts/run_project.py --list
```

Run a project from the repo root:

```bash
python3 scripts/run_project.py 2048
python3 scripts/run_project.py arcade-menu
python3 scripts/run_project.py pong
python3 scripts/run_project.py tetris-sawblades
python3 scripts/run_project.py covid-analysis
python3 scripts/run_project.py td1-basics
```

Check that project entry files compile and imports are available:

```bash
python3 scripts/check_projects.py
```

## 4. Dependencies

Install dependencies through the setup script or directly:

```bash
python3 -m pip install -r requirements.txt
```

External Python packages are listed in `requirements.txt`. `tkinter` is provided by the OS Python package on many Linux installs, so install it through your system package manager if it is missing.

`games/arcade-menu/winsound.py` is a Linux compatibility shim for the Windows-only `winsound` import used by the archived game code.

---

# Archive de projets Python

Ce depot contient des projets Python de premiere annee copies depuis un export OneDrive, puis nettoyes pour une structure adaptee a GitHub.

L'IA a ete utilisee pour corriger un lanceur GUI et pour rediger ce README de depot. Le code des projets et des jeux eux-memes est sinon entierement ecrit a la main, avant GPT.

## 1. Contenu

### Programmes de donnees et console

| Programme | Emplacement | Description |
| --- | --- | --- |
| Analyse des vaccinations COVID | `data-analysis/covid-vaccination-analysis/` | Projet Tkinter/analyse de donnees utilisant des fichiers CSV, des graphiques et une exploration simple de donnees/ML. |
| Bases TD1 | `data-analysis/td1-basics/` | Menu console avec des utilitaires mathematiques et petits exercices: integrales, racines, trajectoire de volley, quiz, anniversaires et jeu de des. |

### Jeux

| Jeu | Emplacement | Comment jouer |
| --- | --- | --- |
| 2048 | `games/2048/` | Depuis le menu, demarrer avec Play, Entree ou Espace. Deplacer les tuiles avec les fleches, `ZQSD` ou `WASD`. `R` recommence, `M` retourne au menu, `L` sauvegarde, `P` quitte. |
| Menu arcade | `games/arcade-menu/` | Lanceur GUI pour Pong, Morpion/Tic-Tac-Toe et Flappy Bird. Le lanceur GUI a ete corrige avec l'aide de l'IA; pas les jeux. |
| Pong arcade | `games/arcade-menu/` | Ouvrir depuis le menu arcade. La raquette gauche utilise `W/S` ou `Z/S`; la raquette droite utilise les fleches Haut/Bas. |
| Morpion / Tic-Tac-Toe | `games/arcade-menu/` | Ouvrir depuis le menu arcade. Cliquer sur une case vide pour placer la marque du joueur courant. Utiliser le bouton de redemarrage pour reinitialiser. |
| Flappy Bird | `games/arcade-menu/` | Ouvrir depuis le menu arcade. Cliquer dans la zone de jeu pour demarrer/battre des ailes/recommencer. Appuyer sur n'importe quelle touche pour mettre en pause ou reprendre. |
| Pong autonome | `games/pong/` | La raquette gauche utilise `W/S` ou `Z/S`; la raquette droite utilise les fleches Haut/Bas. |
| Tetris | `games/tetris-sawblades/` | Ouvrir depuis le menu Tetris/Sawblades. Les fleches Gauche/Droite deplacent la piece; la fleche Haut la fait pivoter. |
| There Might Be Saws | `games/tetris-sawblades/` | Ouvrir depuis le menu Tetris/Sawblades. Les fleches Gauche/Droite deplacent le personnage; Espace saute. |

## 2. Structure du projet

```text
data-analysis/
  covid-vaccination-analysis/
  td1-basics/

games/
  2048/
  arcade-menu/
  pong/
  tetris-sawblades/

scripts/
  check_projects.py
  run_project.py
  setup_local_env.sh
```

## 3. Lancer le code

Creer et activer l'environnement local:

```bash
bash scripts/setup_local_env.sh
source .venv/bin/activate
```

Lister les identifiants disponibles:

```bash
python3 scripts/run_project.py --list
```

Lancer un projet depuis la racine du depot:

```bash
python3 scripts/run_project.py 2048
python3 scripts/run_project.py arcade-menu
python3 scripts/run_project.py pong
python3 scripts/run_project.py tetris-sawblades
python3 scripts/run_project.py covid-analysis
python3 scripts/run_project.py td1-basics
```

Verifier que les fichiers d'entree compilent et que les imports sont disponibles:

```bash
python3 scripts/check_projects.py
```

## 4. Dependances

Installer les dependances avec le script de setup ou directement:

```bash
python3 -m pip install -r requirements.txt
```

Les paquets Python externes sont listes dans `requirements.txt`. `tkinter` est fourni par le paquet Python du systeme sur beaucoup d'installations Linux; l'installer via le gestionnaire de paquets du systeme s'il manque.

`games/arcade-menu/winsound.py` est un shim de compatibilite Linux pour l'import Windows-only `winsound` utilise par le code archive.

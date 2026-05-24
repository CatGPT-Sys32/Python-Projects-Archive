import math
import random
from math import*
from random import*

# Menu Du TD
def menuPrincipal():
    while True:
        # affichage du menu
        print("\nBienvenue au Menu-à-tout faire, vous pouvez :")
        print("1 - Calculer une integrale")
        print("2 - Trouver les racines d'une fonction")
        print("3 - Entrainement de Volleyball")
        print("4 - Quiz ENISE")
        print("5 - Les Anniversaires")
        print("6 - Le jeux des Dés")
        # invite de saisie
        saisie = int(input("\nVeuillez saisir le numero de votre choix: "))
        # analyse de la saisie
        if saisie == 1:
            menuint()
        elif saisie == 2:
            menuroots()
        elif saisie == 3:
            volley()
        elif saisie == 4:
            QuizEnise()
        elif saisie == 6:
            yahtzee()
        elif saisie == 5:
            anniv()

# MENU INTEGRALE -----------------------------------------------------------------------------------------------
def menuint():
    print("\nVeuillez choisir une fonction parmi les suivantes: \n 1: Fonction polynome ax^2+bx+c\n 2: ln(ax+b) \n 3: Valeur Absolue de x \n 4: Fonction Exponnetielle \n 5: Fonction polynome du 3eme degrée \n 6: Fonction polynome du 4eme degrée  ")
    gfonction = int(input('Votre Choix: ' ))
#Le choix de la méthode à utliser pour l'integrale
    print("\nVeuillez choisir une méthode parmi les suivantes: \n 1: Monte Carlo \n 2: La méthode des rectangles ")
    choix = int(input('Votre Choix: ' ))
#Lance le bon menu
#RECTANGLES
    if choix == 2:
        r = area(gfonction)#lance les rectangles avec la fonction définie
        print("L'aire sous la courbe est" ,r)#imprime le resultat
#MONTE CARLO
    elif choix == 1:
        k = montecarlo(gfonction)#lance monte carlo avec comme argument la fonction définie
        print("L'aire sous la courbe est" ,k)#imprime le resultat

    print("Fin")
    menuPrincipal()#renvoi au menu principal quand l'operation est terminée

#MONTE CARLO
def montecarlo(gfonction):
#definie la fonction avec les valeurs des coefficients vu auparavant
    if gfonction == 1:
        print("Vous avez choisi la Fonction ax2+bx+c")
        print("\nVeuillez preciser les valeurs des coefficients a,b et c")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        print("fonction définie:", gcoeffa, "x2 +", gcoeffb, "x +", gcoeffc)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**2+gcoeffb*x+gcoeffc#sauvegarde la fonction
    elif gfonction == 2:
        print("Vous avez choisi la fonction ln(ax+b) ")
        print("\nVeuillez preciser les valeurs des coefficients a et b")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        print("fonction définie: ln(", gcoeffa, "x +", gcoeffb, ")")#montre à l'utilisateur la fonction définie
        def f(x):
            return log(gcoeffa*x+gcoeffb)#sauvegarde la fonction
    elif gfonction == 3:
        def f(x):
            return (abs(x))#sauvegarde la fonction
    elif gfonction == 4:
        def f(x):
            return (exp(x))#sauvegarde la fonction
    elif gfonction == 5:
        print("Vous avez choisis la Fontion du 3eme degrée")
        print("\nVeuillez preciser les valeurs des coefficients a,b,c et d")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        gcoeffd = int(input("d :"))
        print("fonction définie:", gcoeffa, "x3 +", gcoeffb, "x2 +", gcoeffc, "x +",gcoeffd)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**3+gcoeffb*x**2+gcoeffc*x+gcoeffd#sauvegarde la fonction

    elif gfonction == 6:
        print("Vous avez choisis la Fontion du 4eme degrée")
        print("\nVeuillez preciser les valeurs des coefficients a,b,c,d et e")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        gcoeffd = int(input("d :"))
        gcoeffe = int(input("e :"))
        print("fonction définie:", gcoeffa, "x4 +", gcoeffb, "x3 +", gcoeffc, "x2 +",gcoeffd, "x +", gcoeffe)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**4+gcoeffb*x**3+gcoeffc*x**2+gcoeffd*x+gcoeffe#sauvegarde la fonction
#Demande de specifier à l'utilisateur les valuers des bornes de l'etude
    print("\nVeuillez preciser l'intervalle [a,b], le maximum (m) et le nombre de points N ")
    a = int(input("a :"))
    b = int(input("b :"))
    m = int(input("m :"))
    N = int(input("N :"))
    j=0
#Pose des points uniformement entre 0 et les bornes, puis calcule le nombre de points sous la fonction
    for k in range(1, N+1) :
        l=uniform(a, b) #Pose des points uniformement selon X
        y=uniform(0, f(m)) # Pose des points selon Y
        if y<=f(l): #si le point est su la courbe, compte le
            j=j+1
    I=(j/N)* (b-a)*f(m)
    return I # Renvoi l'integrale

#METHODE RECTANGLES
#defini la fonction avec les valeurs des coefficients vu auparavant
def area(gfonction):
    if gfonction == 1:
        print("Vous avez choisi la Fonction ax2+bx+c")
        print("\nVeuillez preciser les valeurs des coefficients a,b et c")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        print("fonction définie:", gcoeffa, "x2 +", gcoeffb, "x +", gcoeffc)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**2+gcoeffb*x+gcoeffc #sauvegarde la fonction
    elif gfonction == 2:
        print("Vous avez choisi la fonction ln(ax+b) ")
        print("\nVeuillez preciser les valeurs des coefficients a et b")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        print("fonction définie: ln(", gcoeffa, "x +", gcoeffb, ")")#montre à l'utilisateur la fonction définie
        def f(x):
            return log(gcoeffa*x+gcoeffb)#sauvegarde la fonction
    elif gfonction == 3:
        def f(x):
            return (abs(x))#sauvegarde la fonction
    elif gfonction == 4:
        def f(x):
            return (exp(x))#sauvegarde la fonction
    elif gfonction == 5:
        print("Vous avez choisis la Fontion du 3eme degrée")
        print("\nVeuillez preciser les valeurs des coefficients a,b,c et d")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        gcoeffd = int(input("d :"))
        print("fonction définie:", gcoeffa, "x3 +", gcoeffb, "x2 +", gcoeffc, "x +",gcoeffd)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**3+gcoeffb*x**2+gcoeffc*x+gcoeffd#sauvegarde la fonction
    elif gfonction == 6:
        print("Vous avez choisis la Fontion du 4eme degrée")
        print("\nVeuillez preciser les valeurs des coefficients a,b,c,d et e")
        gcoeffa = int(input("a :"))
        gcoeffb = int(input("b :"))
        gcoeffc = int(input("c :"))
        gcoeffd = int(input("d :"))
        gcoeffe = int(input("e :"))
        print("fonction définie:", gcoeffa, "x4 +", gcoeffb, "x3 +", gcoeffc, "x2 +",gcoeffd, "x +", gcoeffe)#montre à l'utilisateur la fonction définie
        def f(x):
            return gcoeffa*x**4+gcoeffb*x**3+gcoeffc*x**2+gcoeffd*x+gcoeffe#sauvegarde la fonction
#Demande de specifier à l'utilisateur les valuers des bornes de l'etude
    print("\nVeuillez preciser l'intervalle [a,b] et le nombre de rectangles (précision): ")
    a = int(input("a :"))
    b = int(input("b :"))
    n = int(input("Précision:"))
    s = 0
#Divise l'intervalle en rectangles puis "dessine" ses rectanlges
    largeur = (b - a) / n #divise l'intervalle par le nombre de rectanglez
    for k in range(n):
        i = a + (k + 0.5) * largeur
#surface sous la courbe est le nombre de rectangles fois l'aire de ces rectangles
        s = s + largeur * f(i) #aire sous la courbe
    return s

# MENU RACINES
#-----------------------------------------------------------------------------------------------------


def menuroots():
    print("\nVeuillez choisir une méthode parmis les suivantes sachant que le discriminant traite les fonctions de degré 2 et la dichotomie de degré 3 et 4: \n 1: Discriminant \n 2: Dichotomie ")
    l = int(input('Votre Choix: '))
    # Discriminant
    if l == 1:
        discrimenu()
    # Dichotomie
    elif l == 2:
        dichomenu()


def discrimenu():
    # Demande de specifier à l'utilisateur les valeurs des coefficients
    print("\nVous avez choisi de calculer les racines d'une fonction polynome du second degré ax**2+bx+c\nVeuillez preciser les valeurs de a,b et c")
    a = int(input("a :"))
    b = int(input("b :"))
    c = int(input("c :"))
# Lance le discriminant avec les coefficients
    r = discriminant(a, b, c)
    print("La/les racines de votre fonction polynome est/sont", r)

# Dichotomie menu


def dichomenu():
    print("\nOn cherche une solution dans un intervalle [a,b]\nDonnez:")
    q = int(input("a :"))
    y = int(input("b :"))
    h = dicho(q, y, 0.001)#0.001 est la précision
    print("La/les racines de votre fonction polynome est", h)

# Cacul du Discriminant
def discriminant(a, b, c):
    # la fonction ax^2+bx+c
    def f(x):
        return a*x**2+b*x+c
# calcule le discriminant comme en cours avec delta =0, <0 ou >0
    delta = b*b-4*a*c
    if delta == 0:
        return -b/(2*a)
    elif delta > 0:
        l = (-b-sqrt(delta))/(2*a) # - racine
        m = (-b+sqrt(delta))/(2*a) # + racine
        return l, m
    else:
        return ("imaginaires")

# Calcul de la dichotomie
# Demande ici quel degree de polynome on traite et lance la fonction qui correspond avec les coefficients


def dicho(q, y, epsilon):
    print("\nVous avez choisi de calculer les racines d'une fonction polynome")
    g = int(input("Veuillez choisir le dégrée de votre polynome; 3 ou 4: "))
    if g == 3:
        print("Veuillez préciser la valeur des coefficients: ")
        a = int(input("a :"))
        b = int(input("b :"))
        c = int(input("c :"))
        d = int(input("d :"))
        print("fonction définie:", a, "x3 +", b, "x2 +", c, "x +",d)
        def f(x):
            return a*x**3+b*x**2+c*x+d
    elif g == 4:
        print("Veuillez préciser la valeur des coefficients: ")
        a = int(input("a :"))
        b = int(input("b :"))
        c = int(input("c :"))
        d = int(input("d :"))
        e = int(input("e :"))
        print("fonction définie:", a, "x4 +", b, "x3 +", c, "x2 +",d, "x+", e)
        def f(x):
            return a*x**4+b*x**3+c*x**2+d*x+e
    while (y-q) >= epsilon:
        # Tant que epsilon est inferieur à la racine on continue à rétrécir l'intervalle
        t = (q+y)/2
        if f(y)*f(t) <= 0:
            q = t
        else:
            y = t
    return t

# Le Volley--------------------------------------------------------------------
def volley():
    print(" Bienvenue à l'entrainement de Volley. Etant jeune j'adorais le volley, mais malheursement je n'etais pas très fort du tout. Donc pourquoi m'entrainer dans la vie réelle alors que je peux créer un code python qui me dit si j'arrive à servir. Le but du jeux est simple, vous entrez comme donnée l'angle de lancer et la balle doit atterrir de l'autre coté du filet pour considerer l'engagement comme réussit. Bonne chance :) ")
    volleygame()


def volleygame():
    def f(x, y):
        # Equation de la trajectoire
        return (float(-1/(40*math.cos(x)**2)*y**2+math.tan(x)*y+1))
    x = float(
        input("Veuillez spécifier l'angle de lancer(compris entre 0° et 90°) : "))
    x = math.radians(x)  # degree en radians
    hauteur = []
    for i in range(19): #18m le terrain
        y = float(i)
        a = float(round(f(x, y), 2))
        hauteur.append(a)
    print("Hauteur maximale de la balle atteinte", max(hauteur))
    print("Hauteur au filet", hauteur[9])
    print("Hauteur a 18m (l'autre bout du terrain)", hauteur[18])
    if (hauteur[9] > 2.45):
        if (hauteur[18] <= 0):#Si ta hauteur à 18m est inferiere ou égal à 0, la balle compte
            print("Engagement réussi, bravo champion!!")
            menuPrincipal()
        else:
            print("Tu as tiré comme un bourrin et as raté le terrain. Recommence") #plus que 0
            volleygame()
    else:
        print("La balle touchera le filet, c'est raté") #hauteur entre 0 et 9 inferier a 2.45 (hauteur du filet)
        volleygame()


# Quiz Enise -------------------------------------------------------------------

def QuizEnise():
    print("\n Bienvenue au Quizz-ENISE ; Le principe est très simple; Moi(le codeur)vous pose des questions sur notre promo et sur l'ENISE et si vous répondez juste, vous gagnez un point. Etes vous préts à Jouer? \n 1) Oui \n 2) Non")
    answer = int(input(" Votre Décision :"))
    score = 0  # score du jouer
# Chaque question marche sur le meme principe, on a un choix mutliple et le code lance un reponse et ajoute 1 point au score si c'est la bonne réponse qui as été definie
    if answer == 1:
        answer = int(
            input("\n Question 1: Quelle est la meilleure promo de l'ENISE? (un chiffre): "))
        if answer == 63:
            score += 1
            print("Toute autre réponse a part celle si serait fausse")
        else:
            print("La seule est unique bonne réponse c'est la promo 63")
        answer = int(input(
            "\n Question 2: GC ou GM les meilleurs? \n 1) GC \n 2) GM \n La réponse? "))
        if answer == 1:
            score += 1
            print("Pratiquement un point cadeau ça")
        else:
            print("GM c'est bien mais nous savons tous que GC c'est vastement supérieur'")
        answer = int(input(
            "\n Question 3: Ce projet mérite-t-il un 20/20? \n 1) OUI!!!! \n 2) Non Désolé \n Votre avis:"))
        if answer == 1:
            score += 1
            print("Eh ben je suis ravi!, +1 point")
        else:
            print(
                "J'aurais préferé avoir 20/20 mais ce n'est pas moi qui note les TDs :) ")
        answer = int(input(
            "\n Question 4:La meilleure prépa à Saint-Etienne? \n1) Les Mines \n2) L'ENISE \n3) L'école de Commerce \nLA BONNE réponse: "))
        if answer == 1:
            score -= 1
            print(
                "Je suis extremement déçu... -1 point (eh oui j'ai le droit de faire ça c'est mon code)")
        elif answer == 2:
            score += 1
            print("L'ENISE n'est pas juste un école, c'est une famille à vie'")
        elif answer == 3:
            score -= 1
            print("Bien tenté")
        answer = int(input(
            "\n Question FINALE: Avez vous aimez ce petit quizz? \n 1) Oui! \n 2) Non  \n A vous de jouer:"))
        if answer == 1:
            score += 1
            print("YOUPIIIIII")
        else:
            print("Mes excuses alors")
    else:
        print("D'accord, vous n'etes pas très joueur, à bientot <3 ")
        menuPrincipal()  # quitte le jeux
    print("Merci d'avoir joué, votre score final est de",
          score, "sur 5, Au revoir")


# Yahtzee------------------------------------------------------------------------------------
def yahtzee():
    # Introduction au yahtzee
    print("Bienvenue au yahtzee python, le but du jeu est d'avoir et de tomber sur une famille de dés pour gagner (une version plus simple du vrai yahtzee qui as plusieurs familles et il faut toutes les faire. Le programme va rouler des dés, et ensuite va vous demander lequels garder. Vous pouvez aussi lui demander d'imprimer toutes familles possible pour voir laquel vous voudriez avoir, bonne chance! '")
    print("Voudriez vous voir toutes les options possibles ou commencer à jouer? \n\n\n1) Commencer le jeux \n2) Voir les familles ")
    début = int(input("Votre Choix: "))
    if début == 1:
        # lance l'interface yahtzee
        yahtzeedés()
    elif début == 2:
        # Explique les regles
        yahtzeefamilles()


def yahtzeefamilles():
    print("\n\nVoici les règles du Yahtzee, le but est de rouler des dés et d'essayer de faire le plus de combinaisons possibles. Voici les combinaisons: \n\n Les simples:\nObtenir le maximum de 1\nObtenir le maximum de 2\nObtenir le maximum de 3\nObtenir le maximum de 4\nObtenir le maximum de 5\nObtenir le maximum de 6\n\n Les suites:\nObtenir trois dés de même valeur \nObtenir quatre dés de même valeur\n5 dés de la meme valeur, yahtzee! ")
    regles = int(input("\nAvez vous compris les règles? \n1)Oui \n2)Non \n"))
    if regles == 1:
        # Lance le jeux
        yahtzeedés()
    elif regles == 2:
        # Donne le deroulement d'une partie
        print("Voici la définition de Wikipedia du Yahtzee: Le jeu se déroule tour à tour. A leur tour, chaque joueur lance les cinq dés dans le but d'obtenir une figure (c'est-à-dire, un arrangement particulier des dés) permettant de marquer des points. Le joueur a le droit à trois lancers de dés par tour. Après chaque lancer, il peut choisir de mettre de côté certains de ces dés, et relancer le reste")
    final = int(
        input("\nPouvons nous commencer?\n1)Oui 2)Non(termine la partie) \nRéponse: "))
    if final == 1:
        # Lance le jeux
        yahtzeedés()
    elif final == 2:
        # termine la partie et renvoi au menu du TD
        menuPrincipal()

import random
# Partie interface
def yahtzeedés():
    ScoreJoueur = 0  # Score initial
    for x in range(1, 6):  # Une partie se joue en 5 tours, 1-5
        # Imprime le tour du jouer
        print("\n\nTour " + str(x) + "!")  # imprime le numero du tour
        dés = []
        for x in range(5):
            dés.append(random.randint(1, 6))  # 6 dés aleatoires
# Dés roulés
        print("\nLancé 1: ", end="")  # Numero du lancé
        for x in range(len(dés)):
            # Imprime les dés
            if x < len(dés) - 1:
                print(dés[x], end=" ")
            else:
                print(dés[x])

# Quels dés garder
        save = input("Quels dés voudriez vous garder? (1,2,3,4,5)")
        save = save.split(',')  # sépare notre liste en caractères
        print("\nLancé 2: ", end="")
        for x in range(5):
            if str(x + 1) not in save:
                # tout nos dés pas dans notre liste sauvergardée, on relance
                dés[x] = random.randint(1, 6)
            if x < len(dés) - 1:
                print(dés[x], end=" ")
            else:
                print(dés[x])
        dés.sort()
        score = noScore(dés)
        # N'as pu etre terminé, mais si il fonctionnait, il imprimerai notre score finale avec les familles
        ScoreJoueur = ScoreJoueur + score

# Partie Calcul
def duplicates_search(dés):
    total = 0
    for die in range(6):  # itère les valeurs possibles, cherche des dés identiques
        die += 1    # ajustement pour valeur du dé
        # Début des recherches (boucle)
        if dés.count(die) >= 3:
            num_of_identical_dices = dés.count(die)
            # Cases
            if num_of_identical_dices == 5:
                print("Yahtzee!", die)
                total= total+ 50
            elif num_of_identical_dices == 4:
                print("Square (4 dés)", die)
                total= total + 10
            else:  # Three or Full house case
                dices_copy = dés.copy()
                for x in range(3):
                    dices_copy.remove(die)
                # Full house
                if dices_copy[0] == dices_copy[1]:
                    print("Full house avec", die,
                          " et double de: ", dices_copy[0])
                    total=total+ 25
                else:  # 3 identical dices
                    total = total+ 5
                    print("Brelan! de", die)
    return total

# Suites
def straight(dés):
    straight = 1
    for index in range(len(dés)):
        current = index
        count = 1
        while (current != -1):
            if current + 1 < len(dés):
                # Affecte une valeur au dés, et si ces valeurs sont croissantes, de combien sont elles croissantes, ex: 1,2,3,4 = 4 suite, donc straight == 4
                if int(dés[current + 1]) - int(dés[current]) == 1:
                    current = current + 1
                    count = count + 1
                elif int(dés[current + 1]) == int(dés[current]):
                    current = current + 1
                else:
                    current = -1
            else:
                current = -1
            if count > straight:
                straight = count
# Cherche le bonne argument, une suite est soit de 4 ou de 5 dés, certains yahtzee font des suites de 3 aussi
    if straight == 4:
        print("Petite suite")
        return 30
    elif straight == 5:
        print("Grande Suite")
        return 40
    else:
        return 0
# Renvoi ici le score a affiché selon le tour joué, nas pas d'importance car il n'existe pas de score final


def noScore(total):
    score = duplicates_search(total)  # demande a of kind si il y as un score
    if score == 0:
        score = straight(total)  # sinon on cherche si les suites ont marchés
    if score == 0:
        print("Raté, 0 points")  # tout echoue, on as donc 0 points
    return score  # imprime le score obtenu

#Anniversaire-----------------------------------------------------------------------------
def anniv():
    n=1961
    for k in range (62): # entre 1961 et 2022
        dates=[]
        for i in range (100):
            dates.append (randint(1,365)) # liste de 100 anniversaires
        c=set (dates) # fonction sans les doublons
        if len(dates)==len(list(c)):# différence des composantes dans les deux listes
            print(n+k)
    print("Si aucune année(s) n'as été affichée, cela prouve bien qu'il y a au moins deux étudiants qui sont nés le même jour. L'énoncé de l'exercice est donc correct. Si on faisait le même test avec 10 élèves on trouverait bien moins d'élèves nés le même jour.")
#----------------------------------------------------------------------------------------
menuPrincipal()

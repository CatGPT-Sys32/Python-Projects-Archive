#Librairies a importer
import csv
import matplotlib.pyplot as plt
import tkinter as tk
import os
import pandas as pd
import numpy as np
#Variables globales
global choixcouleurvaccin,choixstyle,choixcouleurcovid
#Parties specifiques a importer
from sklearn.ensemble import RandomForestRegressor
from tkinter import ttk
#Definitions des valeurs des variables globales
choixcouleurcovid = 'r'
choixcouleurvaccin = 'b'
choixstyle = '-'


##INDEX (Approximatif)
# Ligne 33 - 51     Lecture des CSV
# Ligne 56 - 88     Fenetre des Graphiques
# Ligne 93 - 105    Sauvegarde des Graphiques
# Ligne 111 - 188   Tracer des Graphiques
# Ligne 191 - 200   Calcul Moyenne
# Ligne 203 - 248   Menu Principaux
# Ligne 252 - 348   Menu Covid,Vaccin et Comparaison
# Ligne 351 - 358   Menu pour la moyenne
# Ligne 360 - 400   Pamarmetres
# Ligne 403 - 435   Experimental

## Lecture des CSV

# lecture d'un fichier de données au format CSV
def lireCSV(nomFichier):
    # ouverture en lecture du fichier csv
    with open(nomFichier, "r", encoding="utf8") as fichier :
    # on crée un objet reader, de type itérateur
        contenu = csv.reader(fichier, delimiter=';')
    # on transforme l'itérateur en liste
        tab =  list(contenu)
    # On renvoie la liste
    return tab

def lireCSVvirgule(nomFichier):
    # ouverture en lecture du fichier csv
    with open(nomFichier, "r", encoding="utf8") as fichier :
    # on crée un objet reader, de type itérateur
        contenu = csv.reader(fichier, delimiter=',')
    # on transforme l'itérateur en liste
        tab =  list(contenu)
    # On renvoie la liste
    return tab

## Menu pour la fenetre

def window_maker(nomFichier,wml):
    # Crée la fenetre
    root = tk.Tk()
    root.title("Dates")
    # Creer une zone de texte pour écrire
    listbox = tk.Listbox(root, width=50, height=100)
    listbox.pack()
    weeks = lireCSV(nomFichier)
    # Lecture des dates du CSV
    dates = [weeks[i][17] for i in range(1,len(weeks))]
    # Import des dates du CSV
    for i, date in enumerate(dates):
        listbox.insert(i, f"{i+1}. {date}")
    # Bare de scroll sur la fenetre
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=listbox.yview)
    scrollbar.pack(side="right", fill="y")
    listbox.configure(yscrollcommand=scrollbar.set)
    # Lance la tkinter box
    root.mainloop()

def window_makervirgule(nomFichier,wml):
   # Crée la fenetre
    root = tk.Tk()
    root.title("Dates")
    # Creer une zone de texte pour écrire
    listbox = tk.Listbox(root, width=50, height=100)
    listbox.pack()
    weeks = lireCSVvirgule(nomFichier)
     # Lecture des dates du CSV
    dates = [weeks[i][wml] for i in range(1,len(weeks))]
    # Import des dates du CSV
    for i, date in enumerate(dates):
        listbox.insert(i, f"{i+1}. {date}")
    # Bare de scroll sur la fenetre
    scrollbar = ttk.Scrollbar(root, orient="vertical", command=listbox.yview)
    scrollbar.pack(side="right", fill="y")
    listbox.configure(yscrollcommand=scrollbar.set)
    # Lance la tkinter box
    root.mainloop()

## Sauvegarde des graphiques

def Menu_sauvegarde():
    print("Voudriez vous sauvegarder le graphique crée? ")
    choix = input("Oui ou non? : ")
    #Lance le code avec le choix de l'utlisateur
    sauvegarde_des_graphes(choix)

def sauvegarde_des_graphes(choix):
    if choix.lower() == "oui":
        filename = input("Veuillez entrer le nom du fichier que vous voudriez creer: ")
        #Créer un fichier selon le OS, avec comme nom celui défini par l'utlisateur
        filepath = os.path.join(os.path.expanduser("~"), "Desktop", filename + ".png")
        plt.savefig(filepath)
        #Imprime le path
        print("Graphique sauvegardé " + filepath)
    else:
        plt.show()


## Calculs pour les tracés

def tracerNuagevide(debut,fin):
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    # lecture du fichier de points
    points = lireCSV('cascovid.csv')
    # liste des abscisses des points
    x = [points[i][15] for i in range(debut,fin)]#1 = colone/ i = ligne
    # liste des ordonnées des points
    y = [int(points[i][3]) for i in range(debut,fin)]
    # tracé du nuage de points (.) en bleu (b) avec le titre de la courbe
    plt.plot(x, y, '{}{}'.format(choixcouleurcovid,choixstyle), label="Cas Covid")
    # fait l'integrale
    plt.fill_between(x, y, color=choixcouleurcovid, alpha=0.2)
    # Ajoute un legende
    plt.legend()
    # Ajoute des légende X et Y
    plt.xlabel('Numéros des Semaines')
    plt.ylabel('Cas COVID-19')
    # affichage des valeurs min et max de l'étude
    print("Valeur minimum: ", min(y))
    print("Valeur Maximal: ", max(y))
    Menu_sauvegarde()
    plt.show()

def tracerHistogramme(debut,fin,moy):
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    # lecture du fichier de points
    points = lireCSV('cascovid.csv')
    # liste des abscisses des points
    x = [points[i][15] for i in range(debut,fin)]#1 = colone/ i = ligne
    # liste des ordonnées des points
    y = [int(points[i][3]) for i in range(debut,fin)]
    # tracé de l'histrogramme
    plt.bar(x, y, color=choixcouleurcovid,edgecolor = 'black')
    #Ajoute la moyenne
    plt.axhline(moy, color='black', linewidth=2,label="Moyenne des cas")
    # affichage et demande de sauvegarde
    Menu_sauvegarde()
    plt.show()


def TracerComparatif(debut,fin):
    #Pour les dates
    j = 5
    #Pour les cas covid
    points = lireCSV('cascovid.csv')
    #Pour les vaccinations
    vacc = lireCSVvirgule('vaccinations.csv')
    #Prends les dates
    X = [points[i][15] for i in range(debut,fin)]
    #Cas covid
    y = [int(points[i][3]) for i in range(debut,fin)]
    #Vaccinations
    z = [float(vacc[i][j]) for i in range(debut,fin)]
    plt.plot(X, y, color=choixcouleurcovid, label='Cas Covid')
    plt.plot(X, z, color=choixcouleurvaccin, label='Vaccinations')
    plt.xlabel("Semaines")
    plt.ylabel("Données")
    plt.title("Comparaisons des cas et des vaccinations")
    plt.legend()
    Menu_sauvegarde()
    plt.show()

def TracerNuageVaccin(debut,fin,j):
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    # lecture du fichier de points
    points = lireCSVvirgule('vaccinations.csv')
    # liste des abscisses des points
    x = [points[i][15] for i in range(debut,fin)]#1 = colone/ i = ligne
    # liste des ordonnées des points
    y = [float(points[i][j]) for i in range(debut,fin)]
    # tracé du nuage de points avec comme aergument les parametres
    plt.plot(x, y, '{}{}'.format(choixcouleurvaccin,choixstyle), label="Vaccinations")
    # intégrale
    plt.fill_between(x, y, color=choixcouleurvaccin, alpha=0.2)
    # Ajoute la legend
    plt.legend()
    # Nom sur X et Y
    plt.xlabel('Numéros des Semaines')
    plt.ylabel('Vaccinations')
    # affichage
    print("Valeur minimum: ", min(y))
    print("Valeur Maximal: ", max(y))
    Menu_sauvegarde()
    plt.show()

## Calculs pour la moyenne

def moyenne(debut,fin):
    #Conditions initiales
    somme = 0
    points = lireCSV('cascovid.csv')
    #On prends l'intervalle
    for i in range(debut,fin):
        #On fait la somme de tout les points
        somme = somme + int(points[i][3])
    #LE nombre de jours // semaines
    nombre = fin - debut
    #On divise
    moy = somme/nombre
    return moy

## Fonctions pour le menu principal

def menuPrincipal():
    while True:
        # affichage du menu
        print("\nVous pouvez :")
        print("1 - Afficher des points issus d'un CSV")
        print("2 - Parametrer les graphiques")
        print("3 - Partie Experimentale")
        # invite de saisie
        saisie = input("\nVotre choix : ")
        # passage en minuscules de la saisie
        saisie = saisie.lower()
        # analyse de la saisie
        if saisie=="2":
            Parametres()
        elif saisie=="1":
            menuPoints()
        elif saisie == "3":
            MenuExperimental()
        else:
            print("Saisie incorrecte")


def menuPoints():
    # la liste des fichiers disponibles
    lesfichiers = ['cascovid.csv','vaccinations.csv','Comparaison','Quitter']
    while True:
        # affichage du menu
        print("\nPrière de spécifier ce que vous voulez étudier: Cas COVID ou les Vaccinations, Comparaison des deux ou Q pour quitter:")
        for i in range(len(lesfichiers)) :
            print(i+1,'-',lesfichiers[i])
        # invite de saisie
        saisie = input("\nVotre choix : ")
        # passage en minuscules de la saisie
        saisie = saisie.lower()
        # analyse de la saisie
        if saisie == 'q' or saisie == '4':
            # quitte le menu principal
            menuPrincipal()
        elif saisie == '1':
            MenuCovid(lesfichiers[int(saisie)-1])
        elif saisie == '2':
            MenuVaccin(lesfichiers[int(saisie)-1])
        elif saisie == '3':
            MenuComparaison()


## Menu pour interface covid

def MenuCovid(nomFichier):
    saisie = int(input("\nVeuillez specifiez ce que vous voulez étudier: \n1) La totalité de la periode de la maladie \n2) Une periode spécifique de la maladie \n3) Une année spécifique \n Votre choix: "))
    if saisie == 1:
        #Lance le code sans difference
        debut = 1
        fin = 132
        tracerNuagevide(debut,fin)
        MenuMoyenne(debut,fin)
    elif saisie == 2:
        wml = 17
        print("\nVeuillez specifier la premiere semaine et la derniere semaine de l'étude souhaitée. Veuillez regarder la fenetre qui c'est ouverte. Veuillez retenir le chiffre de votre semaine et fermer la fenetre pour continuer.")
        window_maker(nomFichier,wml)
        #Customise la longeur de l'étude
        debut = int(input("Début de l'étude (Chiffre du jour): "))
        fin = int(input("Fin de l'étude (Chiffre du jour): "))
        fin = fin + 1
        #Lance le code avec les année
        tracerNuagevide(debut,fin)
        MenuMoyenne(debut,fin)
    elif saisie == 3:
        print("Quelle Année voudriez vous étudier? 2020,2021 ou 2022 ")
        annee = int(input("Votre choix: "))
        #Créer les parametres pour les années
        if annee == 2020:
            debut = 1
            fin = 32
        elif annee == 2021:
            debut = 32
            fin = 84
        elif annee == 2022:
            debut = 84
            fin = 132
        tracerNuagevide(debut,fin)
        MenuMoyenne(debut,fin)

## Menu pour interface Vaccins

def MenuVaccin(nomFichier):
    leschoix = ['Jours (Doses Totales) ','Semaines (Doses Admnisistrés)','la Totalité','Quitter']
    print("Quelle periode de temps voudriez vous étudier?")
    for i in range(len(leschoix)) :
        print(i+1,'-',leschoix[i])
    vaccins = int(input("Votre choix: "))
    if vaccins == 1:
        j = 3 # date journalieres
        wml = 0 #template des dates pour la tkinter
        print("\nVeuillez specifier le premier jour et le dernier jour de l'étude souhaitée. Veuillez regarder la fenetre qui c'est ouverte. Veuillez retenir le chiffre de vos jours et fermer la fenetre pour continuer.")
        window_makervirgule(nomFichier,wml)
        debut = int(input("Début de l'étude (Chiffre de la semaine): "))
        fin = int(input("Fin de l'étude (Chiffre de la semaine): "))
        fin = fin + 1 #rectifie la difference d'affiche entre python et tkinter
        TracerNuageVaccin(debut,fin,j)
    if vaccins == 2:
        wml = 17 #template des dates pour la tkinter
        j = 5 # dates des semaines
        print("\nVeuillez specifier la premiere semaine et la derniere semaine de l'étude souhaitée. Veuillez regarder la fenetre qui c'est ouverte. Veuillez retenir le chiffre de votre semaine et fermer la fenetre pour continuer.")
        window_makervirgule(nomFichier,wml)
        debut = int(input("Début de l'étude (Chiffre de la semaine): "))
        fin = int(input("Fin de l'étude (Chiffre de la semaine): "))
        fin = fin + 1 #rectifie la difference d'affiche entre python et tkinter
        TracerNuageVaccin(debut,fin,j)
    if vaccins == 3:
        print("Voudriez vous le graphique en vaccinations totales (1) ou nouvelles vaccinations (2) ? ")
        graph = int(input("Votre choix:  "))
        #Créer les parametres pour les semaines ou jours avec j la légende
        if graph == 1:
            j = 2
            debut = 1
            fin = 701
            TracerNuageVaccin(debut,fin,j)
        elif graph == 2:
            j = 5
            debut = 1
            fin = 81
            TracerNuageVaccin(debut,fin,j)
    elif vaccins == 4:
        menuPoints()

## Menu pour la comparaisons

def MenuComparaison():
    print("Bienvenue au menu de comparaison; ici nous allons comparer les nouvelles vaccinations par semaines et les cas covid par semaines. A noter l'étude est reduite car le début de l'épidemie et la phase de vaccination n'est pas la meme. Si vous ne l'avez pas encore fait, veuillez parametrer les couleurs des courbes sinon elles seront affectées les couleurs par defaut.")
    compa = int(input("Voudriez vous etudier la totalité des deux études (1) ou des dates précise (2)?: "))
    if compa == 1:
        debut = 1
        fin = 101
        #Juste pour la totalité
        TracerComparatif(debut,fin)
    elif compa == 2:
        #Creer une fenetre
        wml = 17
        nomFichier = 'vaccinations.csv'
        #lance la fenetre
        window_makervirgule(nomFichier,wml)
        #invite la saisie
        debut = int(input("Début de l'étude (Chiffre de la semaine): "))
        fin = int(input("Fin de l'étude (Chiffre de la semaine): "))
        fin = fin + 1 #recifie
        #lance la comparaison
        TracerComparatif(debut,fin)


## Menu pour la moyenne

def MenuMoyenne(debut,fin):
    #invite la saisie
    saisie = input("Voulez vous faire la moyenne de cas par semaine sur la periode étudiée?: ")
    saisie = saisie.lower()
    if saisie == "oui":
        #si oui on lance le calcul
        m = moyenne(debut,fin)
        tracerHistogramme(debut,fin,m)
    else:
        #sinon on revient en arriere
        menuPoints()

## Menu pour les parametres

def Parametres():
    #definie les variales globales
    #ici le code n'est pas commenté car c'est le meme principe que tout les menus
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    print('\n\nBienvenue au parametres des graphiques, que voudriez vous parametrer? \n1 - Les couleurs \n2 - Le style de graphique \nq - Quitter')
    parametre = input("\nVotre choix: ")
    if parametre == '1':
        print("Veuillez choisir le graph que vous voulez customiser: ")
        lesgraphs = ['v - vaccinations','c - covid']
        for i in range(len(lesgraphs)) :
            print(lesgraphs[i])
        parametregraph = input("Votre choix: ")
        parametregraph.lower()
        if parametregraph == "c" or parametregraph == "covid":
            Parametrecovid()
        else:
            Parametrevaccin()
    elif parametre == "2":
        lesstyles = ['+','-','.','o']
        for i in range(len(lesstyles)):
            print(lesstyles[i])
        choixstyle = input("\nVeuillez entrer le symbole de votre choix: ")
        Parametres()
    elif parametre == 'q':
        return


def Parametrecovid():
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    lescouleurs = ['b - bleu','g - vert','r - rouge','c - cyan','m - magenta','y - jaune','w - blanc']
    for i in range(len(lescouleurs)) :
        print(lescouleurs[i])
    choixcouleurcovid = input("\n\nVeuillez spécifiez la couleur de votre choix pour le graphique \n Lettre de votre coleur:   ")
    Parametres()

def Parametrevaccin():
    global choixcouleurvaccin,choixstyle,choixcouleurcovid
    lescouleurs = ['b - bleu','g - vert','r - rouge','c - cyan','m - magenta','y - jaune','w - blanc']
    for i in range(len(lescouleurs)) :
        print(lescouleurs[i])
    choixcouleurvaccin = input("\n\nVeuillez spécifiez la couleur de votre choix pour le graphique \n Lettre de votre coleur:  ")
    Parametres()

## PARTIE EXPRERIMENTALE

def MenuExperimental():
    print("\n\n Bonjour, ceci est une fonction experimental utilisant le machine learning pour estimer les cas covid de l'ans prochain. La fonction n'as que pour source les cas covid par semaine de 2020 et 2020 et ne prends pas en compte l'immunité collective, la météo, population et tout cela. Je voulais tester mes connaissances en python, ce n'est en aucun cas une represenation réele mais plus comme preuve de concept. \n\n Veuillez parametrer le Machine Learning: ")
    pre = int(input("Vous disposez d'une plage de detail de 1 à 600, veuillez specifier le nombre de fois que le code itere les données ( Plus le chiffre est haut plus le graphique va etre détaillé: \n\n Votre chiffre (1 - 600): "))
    md = int(input("«\n\nCeci est la precision, comprise entre 1 et 10; dicte la variation autorisée comparée au modèle, donc plus ce chiffre est bas, moins les modèles se ressembleront. \n\n Votre choix de variation ( 1- 10): "))
    PredictionsFuture(pre,md)

def PredictionsFuture(pre,md):
    # Va chercher le CSV
    data = pd.read_csv("machinelearninginput.csv")
    # Cnvertissement des dates en dates lisible par le ML
    data["dates_semaines"] = pd.to_datetime(data["dates_semaines"], format="%d/%m/%Y")
    # En utilisant les dates, on compte le nombre de jours depuis le début de l'etude (marche pas tout le temps)
    reference_date = min(data["dates_semaines"])
    data["days"] = (data["dates_semaines"] - reference_date).dt.days
    # On affecte les cas et les dates dans le ML
    X = np.array(data["days"]).reshape(-1, 1)
    y = np.array(data["y"])
    # On fait les calculs (avec les arguments)
    reg = RandomForestRegressor(n_estimators=pre, max_depth=md).fit(X, y)
    # +600 permet d'allonger la plage d'etudes
    dates = np.array([i for i in range(len(data["days"]), len(data["days"])+600)])
    prediction = reg.predict(dates.reshape(-1, 1))
    # Les resultats du modeles et l'estimation
    plt.plot(data["days"], data["y"], label="Cas confirmés")
    plt.plot(dates, prediction, label="Modèle de prédiction STAS")
    plt.xlabel("Jours depuis le début de l'épidemie")
    plt.ylabel("Nombre de cas")
    plt.title("Simulation de Transmission et Avertissement Sanitaire (STAS)")
    plt.legend()
    plt.show()


menuPrincipal()

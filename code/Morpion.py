import os
import Affichages

def afficherMorpion(tableau:list[list[int]]) :
    """
    En entrée : on rentre le tableau correspondant au morpion (une liste de liste d'entiers)

    En sortie : rien

    Procédure servant à faire l'affichage du plateau de morpion
   
    """
    i:int
    j:int
    longueur:int
    hauteur:int

    hauteur=len(tableau)
    longueur=0
    for i in range(hauteur):
        longueur=len(tableau[i])
        print("",longueur*"----")
        print("|",end="")
        for j in range(longueur):
            if tableau[i][j]==0:  #Si la valeur est de 0 alors case vide
                print("   |",end="")
            elif tableau[i][j]==1: #si la valeur est de 1 rempli par le joueur 1
                print(" x |",end="")
            else : # si la valeur est autre que 0 ou 1 alors rempli par le joueur 2
                print(" o |",end="")
        print("")
    print("",longueur*"----")

def saisiremplacement(message:str)->int:
    """
    En entrée : chaine de caractères

    En sortie : un entier

    Fonction qui fait la saisis et vérification de ligne ou colonne
    """
    long : int
    nbr: int

    nbr=1
    long = os.get_terminal_size().columns -2 # calcul la taille de l'écran
    temp=False                                    
    while temp==False:
        Affichages.fonctionafficher(message)                                                            
        nbr = int(input((long//2)*" ")) #l'entré se fera au milieu de l'ecran
        if nbr>=1 and nbr<=3 :
            temp=True    
        else:
            Affichages.fonctionafficher("Mauvaise saisie")
    return nbr-1 # on enleve 1 de maniere à ce que le nombre corresponde aux tableau (liste de liste donc )

def placer(player:int,tableau:list[list[int]]):
    """
    En entrée : un entier et une liste de liste d'entiers
   
    En sortie : rien

    Procédure qui sers à mettre à changer ce qu'il y a à l'intérieur de la liste de liste d'entiers
    """
    ligne:int
    colonne:int

    ligne = saisiremplacement("Saisir une ligne (1-3) : ")
    colonne = saisiremplacement("Saisir une colonne (1-3) : ")

    while tableau[ligne][colonne]!=0: #vérifie que la case ne soit pas déja utilisé
        afficherMorpion(tableau) # si la case est déja utilisé on affiche la grille
        Affichages.afficherligne("La saisie n'est pas valide car déja utilisé")

        ligne = saisiremplacement("Saisir une ligne (1-3) : ") # et on redemande au joueur de rentré une ligne et un colonne
        colonne = saisiremplacement("Saisir une colonne (1-3) : ")

    tableau[ligne][colonne]=player

def verification_morpion(Tableau:list[list[int]],joueur:int)->bool:
    """
    En entrée :  une liste de liste d'entiers et un entier

    En sortie : un booleen indiquant si le joueur à ou non remplie une ligne ,une colonne ou une diagonnale

    Fonction servant à verifier si un joueur vient de remplir les conditions de victoire du Morpion

    """
    i : int
    j : int
    verif : bool

    verif = False
    for i in range(len(Tableau)):
        if Tableau[i][0]==joueur and Tableau[i][1]==joueur and Tableau[i][2]==joueur : #Vérification des lignes
            verif=True
    for j in range(len(Tableau[0])):
        if Tableau[0][j]==joueur and Tableau[1][j]==joueur and Tableau[2][j]==joueur :#Vérification des colonnes
            verif=True
    if Tableau[0][0]==joueur and Tableau[1][1]==joueur and Tableau[2][2]==joueur : #Vérification de la diagonale allant de haut gauche à bas droite
        verif=True
    elif Tableau[0][2]==joueur and Tableau[1][1]==joueur and Tableau[2][0]==joueur:#Vérification de la diagonale allant de haut gauche à bas droite
        verif=True
    return verif

def tab_morpion_plein(Tableau:list[list[int]])->bool:
    """
    Entrée : entre la grille à vérifier (liste de liste remplie d'entier)

    Sortie : renvoie un booléen indiquant si oui ou non le tableau est rempli

    Fonction servant à vérifier si le tableau est plein ou non
   
    """
    i : int
    j : int
    result : bool

    result=True
    for i in range(len(Tableau)): #Pour chaque ligne
        for j in range(len(Tableau[0])): # pour chaque colonne de chaque ligne
            if Tableau[i][j]==0 : #Si le Tableau a un case pas rempli alors
                result=False #le tableau n'est pas plein
    return result


def partie_morpion(Tableau:list[list[int]],j1:str,j2:str)->int:
    """
    En entrée : la grille ainsi que les deux joueurs y participant

    En sortie : le pseudo du joueur gagnant

    Fonction qui sers à faire la partie du morpion et retourne un entier correspondant au gagnant
    """
    vainqueur :int

    vainqueur=5 # un entier correspondant au fait qu'il n'y est pas encore de gagnant
    while vainqueur==5:
        Affichages.fonctionafficher("Tour de "+j1)
        afficherMorpion(Tableau)
        placer(1,Tableau) #On utilise 1 pour reconnaitre que c'est le joueur 1 qui à placé dans la liste
        afficherMorpion(Tableau)
        if verification_morpion(Tableau,1)==True:
            vainqueur=0 # 0 correspond au joueur 1
       
        if tab_morpion_plein(Tableau)==True : #Pour les égalités car le 1er joueur est tj celui qui la fait
            vainqueur=-1 # correspond à l'égalité

        if vainqueur==5 : #Sert a vérifier que le joueur 1 n'a pas déja gagné
            Affichages.fonctionafficher("Tour de "+j2)
            placer(2,Tableau)#On utilise 2 pour reconnaitre que c'est le joueur 2 qui à placé dans la liste
            afficherMorpion(Tableau)
            if verification_morpion(Tableau,2)==True:
                vainqueur=1 # 1 correspond au joueur 2
    return vainqueur 
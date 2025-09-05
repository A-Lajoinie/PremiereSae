import os
import Affichages

def afficherPlateauDeJeu(TabDeJeu:list[list[int]]):
    """Procédure qui affiche le plateau de jeu
    Args:
        TabDeJeu:list[list[int]] correspond au plateau à afficher
    """
    #long:int
    i:int
    j:int
    longueur:int
    hauteur:int

    hauteur=len(TabDeJeu)
    longueur=0
    #long = os.get_terminal_size().columns -2
    for i in range(hauteur):
        longueur=len(TabDeJeu[i])
        print("",longueur*"----")
        print("|",end="")
        for j in range(longueur):
            if TabDeJeu[i][j]==0:
                print("   |",end="")
            elif TabDeJeu[i][j]==1:
                print(" x |",end="")
            else :
                print(" o |",end="")
        print("")
    print("",longueur*"----")

def saisircolonne(ou:list[int])->int:
    """Fonction qui sert à faire saisir à l'utilisateur ou il souhaite jouer

    Args:
        ou:list[int] correspond à l'emplacement ou le dernier pion à été placé

    Return:
        int qui correspond à la colonne qui a été choisis
    """
    temp:bool
    nbr:int
    long:int

    long = os.get_terminal_size().columns -2
    nbr=0
    temp=False                                       
    while temp==False:                                                                
                nbr = int(input((long//2)*" "))
                if nbr>=1 and nbr<=7 :
                    temp=True
                    ou.append(nbr)                              
                else:
                    Affichages.fonctionafficher("Mauvaise saisie")
    return nbr-1

def placerpion(TabDeJeu:list[list[int]],joueur:int,ou:list[int])->list[list[int]]:
    """Fonction qui ajoute un pion a l'emplacement souhaité

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        joueur:int correspond au joueur qui joue
        ou:list[int] correspond à la position du dernier pion joué

    Return:
        retourne le plateau modifié
    """
    i :int 
    test:bool
    colonne:int

    i=1
    test=True
    colonne = saisircolonne(ou)
    while test and i<=6:
        if TabDeJeu[6-i][colonne]==0:
            TabDeJeu[6-i][colonne]=joueur
            test=False
            ou.append(i)
        i = i + 1
    if test:
        afficherPlateauDeJeu(TabDeJeu)
        Affichages.fonctionafficher("Colonne rempli")
        del(ou[-1])
        placerpion(TabDeJeu,joueur,ou)

    return TabDeJeu

def checkwinhorizontalement(TabDeJeu:list[list[int]],ligne:int,col:int,identiter:int)->bool:
    """Fonction qui regarde si la partie est gagné horizontalement par rapport au dernier pion joué

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        ligne:int correspond à la ligne du dernier pion jouuer
        col:int correspond à la colonne du dernier pion jouuer
        identiter:int correspond au nombre associé au joueur

    Return:
        retourne True si la partie est gagné horizontalement False
    """
    i:int
    compteur:int
    test:bool

    compteur=0
    test=False
    i=col
    while i <= min(col+3,6):
        if TabDeJeu[ligne][i]==identiter :
            compteur = compteur + 1
            i = i + 1
        else:
            i=7


    i=col-1
    while i >= max(col+3,0) :
        if TabDeJeu[ligne][i]==identiter :
            compteur = compteur + 1
            i = i - 1
        else:
            i = -1

    if compteur>=4:
        test=True

    return test

def checkwinverticalement(TabDeJeu:list[list[int]],ligne:int,col:int,identiter:int)->bool:
    """Fonction qui regarde si la partie est gagné verticalement par rapport au dernier pion joué

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        ligne:int correspond à la ligne du dernier pion jouuer
        col:int correspond à la colonne du dernier pion jouuer
        identiter:int correspond au nombre associé au joueur

    Return:
        retourne True si la partie est gagné verticalement sinon False
    """
    compteur:int
    i:int
    test:bool
    
    i=ligne
    test=False
    compteur=0
    while i <= min(ligne+3,5):
        if TabDeJeu[i][col]==identiter :
            compteur = compteur + 1
            i = i + 1
        else:
            i=6
        
    j=ligne-1
    while j > max(ligne-3,0):
        if TabDeJeu[j][col]==identiter :
            compteur = compteur + 1
            j = j - 1
        else:
            j=-1
    if compteur==4:
        test=True
    return test

def checkwindiagogauche(TabDeJeu:list[list[int]],ligne:int,col:int,identiter:int)->bool:
    """Fonction qui regarde si la partie est gagné en diagonale de gauche à droite par rapport au dernier pion joué

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        ligne:int correspond à la ligne du dernier pion jouuer
        col:int correspond à la colonne du dernier pion jouuer
        identiter:int correspond au nombre associé au joueur

    Return:
        retourne True si la partie est gagné  en diagonale de gauche à droite sinon False
    """
    compteur:int
    i:int
    j:int
    test:bool

    compteur=0
    test=False
    i = ligne
    j = col
    while i <=min(ligne+3,5) and j >= max(0,col-3):
        if TabDeJeu[i][j] == identiter:
            compteur=compteur+1
            i=i+1
            j=j-1
        else:
            i=-6
            j=-1
    i = ligne-1
    j = col+1
    while i>= max(0,ligne-3) and j <= min(6,col+3):
        if TabDeJeu[i][j]==identiter:
            compteur=compteur+1
            i=i-1
            j=j+1
        else:
            i=-1
            j=7
    if compteur >= 4:
        test =True

    return test

def checkwindiagodroite(TabDeJeu:list[list[int]],ligne:int,col:int,identiter:int)->bool:
    """Fonction qui regarde si la partie est gagné en diagonale de droite à gauche par rapport au dernier pion joué

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        ligne:int correspond à la ligne du dernier pion jouuer
        col:int correspond à la colonne du dernier pion jouuer
        identiter:int correspond au nombre associé au joueur

    Return:
        retourne True si la partie est gagné en diagonale de droite à gauche sinon False
    """
    compteur:int
    i:int
    j:int
    test:bool

    compteur = 0
    test=False
    i = ligne
    j = col

    while i >= max(0,ligne-3) and j >= max(0,col-3):
        if TabDeJeu[i][j] == identiter:
            compteur=compteur+1
            i = i -1
            j = j -1
        else:
            i = -1
            j = -1

    i = ligne + 1
    j = col + 1
    while i <= min(5,ligne+4) and j <= min(6,ligne+4):
        if TabDeJeu[i][j] == identiter:
            compteur = compteur +1
            i=i+1
            j=j+1
        else:
            i=6
            j=6

    if compteur>=4:
        test=True

    return test

def checkwintotalt(TabDeJeu:list[list[int]],ligne:int,col:int):
    """Fonction qui regarde si la partie est gagné 

    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        ligne:int correspond à la ligne du dernier pion jouuer
        col:int correspond à la colonne du dernier pion jouuer

    Return:
        retourne True si la partie est gagné sinon False
    """
    identiter:int
    test:bool

    identiter=TabDeJeu[ligne][col]
    ligne=5-ligne
    test=False
    if checkwinhorizontalement(TabDeJeu,ligne,col,identiter):
        test = True
    if checkwinverticalement(TabDeJeu,ligne,col,identiter):
        test = True
    if checkwindiagodroite(TabDeJeu,ligne,col,identiter):
        test = True
    if checkwindiagogauche(TabDeJeu,ligne,col,identiter):
        test = True

    return test

def jeux(TabDeJeu:list[list[int]],joueur1:str,joueur2:str,ou:list[int])->int:
    """Fonction qui permet de jouer au puissance 4
    Args:
        TabDeJeu:list[list[int]] correspond au plateau de jeu
        joueur1:str correspond au pseudo du joueur1
        joueur2:str correspond au pseudo du joueur2
        col:int correspond à la colonne du dernier pion jouuer
        ou:list[int] correspond à la position de dernier pion jouer

    Return:
        retourne l'entier qui correspond à la position du joueur qui a gagné dans listjoueur
    """
    game:bool
    joueur:int
    listjoueur:list[str]

    game=True
    listjoueur=[]
    listjoueur.append(joueur1)
    listjoueur.append(joueur2)
    joueur=1
    
    while game:
        Affichages.fonctionafficher("Tour de "+listjoueur[joueur-1])
        afficherPlateauDeJeu(TabDeJeu)
        TabDeJeu=placerpion(TabDeJeu,joueur,ou)
        if joueur==1:
            joueur=2
        else:
            joueur=1
        if checkwintotalt(TabDeJeu,ou[1]-1,ou[0]-1):
            game = False
            afficherPlateauDeJeu(TabDeJeu)
            joueur=joueur-2
            Affichages.fonctionafficher(listjoueur[joueur]+" a gagné")


        del(ou[-1])
        del(ou[-1])
    
    return joueur
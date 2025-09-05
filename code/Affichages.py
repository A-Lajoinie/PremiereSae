import os
import getpass

def afficherligne(message : str):
    """
    En entrée : le message à afficher
    """
    long:int

    long = os.get_terminal_size().columns -3


    if len(message)%2==0 :
        print("│",((long-len(message))//2-3)*" ",message,((long-len(message))//2-2)*" "," │") 
    else :
        print("│",((long-len(message))//2-2)*" ",message,((long-len(message))//2-2)*" "," │")

     
def affichermenu():
    """
    En entrée : rien

    En sortie : rien

    Procédure servant à afficher le menu principale 
    """
    long : int

    long = os.get_terminal_size().columns -1
    print("┌"+(long-2)*"─"+"┐")
    afficherligne("Veuillez choisir :")
    print("│",(long-4)*" ","│")
    afficherligne("1. Jouer à la devinette")
    afficherligne("2. Jouer au jeu des allumettes")
    afficherligne("3. Jouer au morpion")
    afficherligne("4. Jouer au puissance 4")
    afficherligne("5. Voir les scores")
    afficherligne("6. Quitter")
    print("└"+(long-2)*"─"+"┘")

def saisirchoix()->int:
    """
    En entrée : rien

    En sortie : renvoie un int correspondant au choix des joueurs sur le menu

    Fonction qui permet de à l'utilisateur de saisir une valeur et de vérifier si la valeur est valide dans le menu 
    """
    temp:bool
    nbr:int
    long:int

    long = os.get_terminal_size().columns -2
    nbr=0
    temp=False                                       
    while temp==False:                                                                
                nbr = int(input((long//2)*" "))
                if nbr>=1 and nbr<=6 :
                    temp=True                             
                else:
                    fonctionafficher("Mauvaise saisie")
                    affichermenu()
    return nbr

def fonctionafficher(phrase:str):
    """
    En entrée : la phrase à afficher (chaine de caractères)

    En sortie : rien

    Procédure servant à faire l'affichage d'une seul phrase en la centrant et en l'encadrant
    """
    long:int

    long = os.get_terminal_size().columns -3
    print("┌"+long*"─"+"┐")
    afficherligne(phrase)
    print("└"+long*"─"+"┘")

def SaisirCtrlEntierBorne(message:str,borninf:int,bornsup:int,messer:str)->int:
    """
    En entrée : en 1er le message à afficher avant de faire l'input (chaine de caractères) ,
    en second l'entier le plus petit que l'utilisateur peut rentrer ,
    en troisème l'entier le plus grand que l'utilisateur peut rentrer ,
    et finalement le message à afficher en cas d'erreur.

    En sortie : l'entier correspondant à ce que l'utilisateur choisira entre les deux bornes

    Fonction qui affiche un message et fais sortir un entier choisis par l'utilisateur entre les deux bornes

    """
    val : int
    long : int
    taille : int

    long = os.get_terminal_size().columns -2
    taille = ((long-len(message))//2)
    print("┌"+long*"─"+"┐")
    val = int(input(("│"+(taille+1)*" ")+message+(taille)*" "+"│"+"\n"+"│"+((long-2)//2)*" "+"-> "))
    print("└"+(long-1)*"─"+"┘")
    while (val<borninf) or (val>bornsup):
        fonctionafficher(messer)
        print("┌"+long*"─"+"┐")
        val = int(input(("│"+(taille+1)*" ")+message+(taille)*" "+"│"+"\n"+"│"+((long-2)//2)*" "+"-> "))
        print("└"+(long)*"─"+"┘")
    return val

def affichermenuscore():
    """
    En entrée : rien

    En sortie : rien

    Procédure servant à afficher le menu des scores
    """
    long : int

    long = os.get_terminal_size().columns -1
    print("┌"+(long-2)*"─"+"┐")
    afficherligne("Veuillez choisir quel score afficher :")
    print("│",(long-4)*" ","│")
    afficherligne("1. afficher le meilleur score au devinettes")
    afficherligne("2. afficher le meilleur score du jeu des allumettes")
    afficherligne("3. afficher le meilleur score au morpion")
    afficherligne("4. afficher le meilleur score du puissance 4")
    afficherligne("5. Quitter")
    print("└"+(long-2)*"─"+"┘")

def SaisirMotDePasseBorne(message:str,borninf:int,bornsup:int,messer:str)->int:
    """
    Fonction qui fait saisir un nombre
    à l'utilisateur et vérifie si il
    est dans les bornes 
    retourn un entier

    """
    val : int
    long : int
    taille : int

    long = os.get_terminal_size().columns -2
    taille = ((long-len(message))//2)
    print("┌"+long*"─"+"┐")
    val = int(getpass.getpass(("│"+(taille+1)*" ")+message+(taille)*" "+"│"+"\n"+"│"+((long-2)//2)*" "+"-> "))
    print("└"+(long-1)*"─"+"┘")
    while (val<borninf) or (val>bornsup):
        fonctionafficher(messer)
        print("┌"+long*"─"+"┐")
        val = int(getpass.getpass(("│"+(taille+1)*" ")+message+(taille)*" "+"│"+"\n"+"│"+((long-2)//2)*" "+"-> "))
        print("└"+(long)*"─"+"┘")
    return val
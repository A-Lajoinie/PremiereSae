import Affichages
import os

def afficheAllumettes(taille:int):
    """
    En entrée récupère une liste d'entier qui correspond à la liste d'allumettes

    Rien en sortie

    Procédure qui sers à afficher les allumettes
    """
    chaine : str # sers à tout afficher en une fois

    chaine=""
    while taille:
        chaine=chaine+"| "
        taille=taille-1
    Affichages.fonctionafficher(chaine)

def saisirPrise(message:str)->int:
    """
    En entrée : une chaine de caractère

    Sors un entier correspondant aux nombre d'allumettes prises

    Fonction qui fait la saisis et vérification de ligne ou colonne
    """
   
    long = os.get_terminal_size().columns -2
    nbr=0
    temp=False                                    
    while temp==False:
                Affichages.fonctionafficher(message)                                                            
                nbr = int(input((long//2)*" "))
                if nbr>=1 and nbr<=3 :
                    temp=True    
                else:
                    Affichages.fonctionafficher("Mauvaise saisie")
    return nbr

def partieAllumettes(nbr_allumettes:int,joueur1:str,joueur2:str)->int:
    """
    En entrée : le nombre d'allumettes (entier), le pseudo du joueur1 (chaine de caractere) et le pseudo du joueur2 (chaine de caractere)

    En sortie : l'entier correspondant au joueur gagnant

    Fonction qui fait la partie du jeu des allumettes
    """
    temp:int # valeur servant à retirer le allumettes
    winner : int #entier correspondant du joueur gagnant

    winner=5
    while winner==5:
        afficheAllumettes(nbr_allumettes)
        temp=saisirPrise("Tour du joueur "+joueur1)
        nbr_allumettes =nbr_allumettes-temp
        if nbr_allumettes<1 :
            winner=1 # 1 correspond au joueur 2
       
        if winner==5: # vérifie que la partie ne sois pas déja terminé
            afficheAllumettes(nbr_allumettes)
            temp=saisirPrise("Tour du joueur "+joueur2)
            nbr_allumettes =nbr_allumettes-temp
            if nbr_allumettes<1 :
                winner=0 # 0 correspond au joueur 1
    return winner
import Affichages
from time import sleep

def devinette(joueur1:str,joueur2:str)->int:
    """Fonction qui gère le jeu de la devinette

    Args:
        joueur1 (str): Pseudo du joueur1
        joueur2 (str): Pseudo du joueur2

    Return:
        int: Retourne un int de valeur 0 ou 1 qui correspond à ou le joueur est dans la listejoueur du programme principale (0 pour le joueur1 et 1 pour le joueur 2)
    """
    nbr_deviner:int
    i:int #variable qui gère le nombre d'essaie
    jeux:bool #booléen qui permet de savoir si la partie est finis ou non
    nbr_test:int #correspond au nombre que le joueur2 donne pour essayer de trouver le nombre
    testj1:int #int qui va servir à savoir si le joueur1 ment ou non (négatif pour un mensonge sinon un positif)
    nbrmensonge:int #correspond au nombre de mensonge restant
    symbole:str #correspond à l'opérant à afficher (supérieur ou inférieur)
    gagnant:int #correspond à la valeur à retourner donc 0 ou 1

    gagnant=-1 #initialisation -> si -1 est retourner alors une erreur est affiché dans le programme
    Affichages.fonctionafficher("Tour de "+joueur1)
    nbr_deviner=Affichages.SaisirMotDePasseBorne("Saisir le nombre à faire deviner(entre 0 et 1000)",0,1000,"Merci de rentrer un nombre entre 0 et 1000 (inclus)")
    jeux=True #permet de commencer la partie
    i=0
    nbrmensonge=3 #le nombre de mensonge total est de base définie sur 3
    symbole=" " #initialisation de la variable on met un espace pour ne pas l'afficher lors de la première itération
    nbr_test=-1 #initialisation de la variable
    while jeux==True and i<=15: #permet de définir le nombre d'essaie ici 15
        Affichages.fonctionafficher("Tour de "+joueur2)
        if not(symbole==" "): #permet de ne pas afficher ↓↓↓ lors de la première itération
            Affichages.fonctionafficher("Le nombre à deviner est "+symbole+" à "+str(nbr_test))
        Affichages.fonctionafficher("Il vous reste "+str(15-i)+" essaies") #affiche le nombre restant de d'essaie
        nbr_test=Affichages.SaisirCtrlEntierBorne("Saisir le nombre que vous proposez(entre 0 et 1000)",0,1000,"Merci de rentrer un nombre entre 0 et 1000 (inclus)")
        i=i+1
        Affichages.fonctionafficher("Tour de "+joueur1)
        Affichages.fonctionafficher(joueur2+" à choisis:"+str(nbr_test)) #affiche ce que le joueur1 à choisis
        if nbr_test==nbr_deviner: #si le joueur à trouvé le nombre
            Affichages.fonctionafficher(joueur2+" à trouvé le nombre")
            jeux=False #arrète le jeu et permet de sortir "proprement"
        else:
            Affichages.fonctionafficher("Tour de "+joueur1)
            if nbrmensonge>0: #si il lui reste des mensonges
                Affichages.fonctionafficher("Il vous reste "+str(nbrmensonge)+" mensonges.")
                testj1=Affichages.SaisirMotDePasseBorne("Saisir un nombre négatif pour utiliser un mensonge sinon saisir un nombre positif (entre -1000 et 1000)",-1000,1000,"Merci de rentrer un nombre entre -1000 et 1000 (inclus)")
                if testj1>=0: #si il décide de ne pas mentir
                    if nbr_deviner > nbr_test:
                        symbole="supérieur"
                    else:
                        symbole="inférieur"
                else: #si il ment
                    nbrmensonge=nbrmensonge-1
                    if nbr_deviner > nbr_test:
                        symbole="inférieur"
                    else:
                        symbole="supérieur"
                   
            else: #si il n'a plus de mensonge
                if nbr_deviner > nbr_test:
                    symbole="supérieur"
                else:
                    symbole="inférieur"
                Affichages.fonctionafficher("Vous n'avez plus de mensonge")
                sleep(1) #sert à faire une pause d'une seconde pour l'éxécution du programme

    if jeux: # si la partie à été finis normalemnt c'est à dire que les 15 essais ont été utilisé
        gagnant=0
        Affichages.fonctionafficher(joueur2+" n'as pas trouvé le nombre")
        Affichages.fonctionafficher(joueur1+" à gagné")
        Affichages.fonctionafficher("Le nombre à deviner était: "+str(nbr_deviner))
    else: # si la partie à été finis prématurément et donc que le nombre à été trouvé
        gagnant=1
        Affichages.fonctionafficher(joueur1+" à perdu")
        Affichages.fonctionafficher("Le nombre à deviner était: "+str(nbr_deviner))
    return gagnant
import Affichages
import Morpion
import Allumettes
from typing import BinaryIO
import pickle
import os
import puissance4
import Devinette

class score :
    devinette:int
    allumettes:int
    morpion:int
    puissance4:int

class joueur :
    pseudo:str
    resultat:score

def getlistjoueur()->list[joueur]:
    """ Fonction qui récupère une liste de joueur dans un fichier save.dat

    Args:
        \

    Return:
        list[joueur] -> retourne tout les joueurs se situant dans le fichier save.dat
    """
    fin:bool #booleen qui permet de fermer de quitter la boucle quand la liste est vide
    f:BinaryIO #ccorrespond au fichier que l'on va ouvrir
    p:list[joueur] #est la liste que l'on va retourner elle peut etre vide

    f=open("save.dat","rb") #ou verture du fichier en mode lecture
    p=[] #initialisation de p
    fin=False 
    while not fin:
        try:
            p.append(pickle.load(f))
        except:
            fin=True
    return p

def savescore(listjoueur:list[joueur]):
    """Procedure qui enregistre les scores sur un fichier save.dat

    Args:
        list[joueur] correspond à la liste des joueurs

    """
    f:BinaryIO
    i:int

    f =open("save.dat","wb")
    for i in range(len(listjoueur)):
        pickle.dump(listjoueur[i],f) #écriture sur le fichier d'un joueur
    f.close

def creerjoueur(listjoueur:list[joueur])->joueur:
    """Fonction qui créer un joueur

    Args:
        list[joueur] correspond à la liste des joueurs

    Return:
        retourne le joueur crée
    """
    player:joueur #correspond à la variable à retourner
    i:int

    player=joueur() #initialisation du joueur
    player.resultat=score() #initialisation du score du joueur
    player.pseudo=saisirstr("Saisir nom de joueur") #affectation du pseudo du joueur
    player.resultat.allumettes=0 #    |
    player.resultat.devinette=0 #     | On initialise tout les scores du joueur
    player.resultat.morpion=0 #       |
    player.resultat.puissance4=0 #    |
    for i in range(len(listjoueur)): # Cette sert à récupérer les scores du joueur si son pseudo éxistait déjà
        if player.pseudo==listjoueur[i].pseudo:
            player.resultat.allumettes=listjoueur[i].resultat.allumettes
            player.resultat.devinette=listjoueur[i].resultat.devinette
            player.resultat.morpion=listjoueur[i].resultat.morpion
            player.resultat.puissance4=listjoueur[i].resultat.puissance4

    return player

def saisirstr(text:str)->str:
    """Fonction fait saisir un str à l'utilisateur en affichant le text en argument à l'écran

    Args:
        test:str correspond au texte à afficher pour la saisie

    Return:
        retourne le str entrée par l'utilisateur
    """
    chaine:str #correspond au str à retourner
    long:int #correspond à la taille de l'écran

    long = os.get_terminal_size().columns -3 #ici on récupère la taille du terminal
    chaine="" #initialisation de la chaine
    Affichages.fonctionafficher(text) 
    print("|",end="")                                                              
    chaine = str(input((long//2-3)*" "+"-> ")) #permet au input d'être centré et d'afficher une flèche
    return chaine

def estila(tab:list[str],element:str)->bool:
    """Fonction qui recherche si un str en entrée est dans une liste en entrée

    Args:
        tab:list[str] correspond à liste où l'on va chercher le str
        element:str correspond à l'élément à chercher dans la liste

    Return:
        retourne un booleen, true si l'élément est dans la liste sinon False
    """
    temp:bool
    i:int

    temp=False
    for i in range(len(tab)):
        if element ==tab[i]:
            temp=True
    return temp

def lirescore2liste(listjoueur:list[joueur])-> list[joueur]:
    """Fonction qui supprime les doublon dans une liste de joueur et qui l'inverse

    Args:
        list[joueur] correspond à la liste à vérifier

    Return:
        retourne à la liste vérifier
    """
    i:int
    tab:list[str] #correspond à la liste de tout les noms qui sont déjà apparu
    maliste:list[joueur] #correspond à la liste trier à renvoyer

    tab=[]
    maliste=[]
    if not(len(listjoueur)==0): #si listjoueur n'est pas vide
        for i in range(len(listjoueur)-1,-1,-1): #on lit la liste de la fin au début
            if not(estila(tab,listjoueur[i].pseudo)): #si le pseudo n'es pas encore apparu alors on l'ajoute
                tab.append(listjoueur[i].pseudo)
                maliste.append(listjoueur[i])
    return maliste

def afficherscore(player:joueur):
    """Procedure qui affiche tout les scores d'un joueur

    Args:
        player:joueur correspond au joueur dont on dooit afficher les scores

    """
    print("Score de",player.pseudo,"pour le jeu de l'allumette:",player.resultat.allumettes)
    print("Score de",player.pseudo,"pour le jeu de la devinette:",player.resultat.devinette)
    print("Score de",player.pseudo,"pour le jeu du puissance 4:",player.resultat.puissance4)
    print("Score de",player.pseudo,"pour le jeu du morpion:",player.resultat.morpion)
    #Fonction pour tester si score des joueur était bien affecter, pas utiliser dans le programme

def AfficherBestScoreAllumettes(lplayer:list[joueur],position:int)->list[joueur]:
    """Fonction qui tout les meilleurs d'une liste et les retire à celle-ci (pour le jeu de l'allumette)

    Args:
        list[joueur] correspond à la liste à afficher
        position:int correspond à la position de ce score dans le classement

    Return:
        retourne la liste en ayant enlevé le meilleur score (tous si il y en a plusieurs)
    """

    best:int #correspond au meilleur score
    nom:list[str] #correspoond au nom de tout ceux qui ont ce meilleur score
    i:int
    meilleur:list[int] #correspond à la localistation de tout ceux qui ont le meilleur score dans lplayer
    val:int #correspond au nombre de 
    long:int #taille de l'écran

    long = os.get_terminal_size().columns -1
    best=0
    nom=[]
    meilleur=[]
    val=0
    for i in range(len(lplayer)): #on parcoure la liste
        if best ==  lplayer[i].resultat.allumettes: #si il à le meilleur score et qu'il existe déjà
            nom.append(lplayer[i].pseudo) #on l'ajoute donc à la liste des meilleur joueur
            meilleur.append(i) #et on ajoute sa position
        elif best < lplayer[i].resultat.allumettes: #si c'est le nouveau meilleur score
            best=lplayer[i].resultat.allumettes #on récupère le nouveau meilleur score
            nom=[] #        | On réinitialise donc 
            meilleur=[]#    | les listes de joueur et des position
            meilleur.append(i)#             |On ajoute
            nom.append(lplayer[i].pseudo)#  |ses coordonnée

    print("┌"+(long-2)*"─"+"┐") #affiche le haut du rectangle
    Affichages.afficherligne("En position "+str(position))#affiche la position
    Affichages.afficherligne("Avec "+str(best)+" points")#affiche le score
    Affichages.afficherligne("")
    for i in range(len(nom)):
        Affichages.afficherligne("Pseudo "+str(i+1)+": "+nom[i])#affiche tout les noms qui ont ce score
    print("└"+(long-2)*"─"+"┘") #affiche le bas du rectangle

    for i in range(len(meilleur)):
        lplayer.pop(meilleur[i]-val) #retire de la liste tout ceux qui ont le meilleur score
        val=val+1
   
    return lplayer

def AfficherBestScoreP4(lplayer:list[joueur],position:int)->list[joueur]:
    """Fonction qui tout les meilleurs d'une liste et les retire à celle-ci (pour le jeu de l'allumette)

    Args:
        list[joueur] correspond à la liste à afficher
        position:int correspond à la position de ce score dans le classement

    Return:
        retourne la liste en ayant enlevé le meilleur score (tous si il y en a plusieurs)
    """

    best:int
    nom:list[str]
    i:int
    meilleur:list[int]
    val:int
    long:int

    long = os.get_terminal_size().columns -1
    best=0
    nom=[]
    meilleur=[]
    val=0
    for i in range(len(lplayer)):
        if best ==  lplayer[i].resultat.puissance4:
            nom.append(lplayer[i].pseudo)
            meilleur.append(i)
        elif best < lplayer[i].resultat.puissance4:
            best=lplayer[i].resultat.puissance4
            nom=[]
            meilleur=[]
            meilleur.append(i)
            nom.append(lplayer[i].pseudo)

    print("┌"+(long-2)*"─"+"┐")
    Affichages.afficherligne("En position "+str(position))
    Affichages.afficherligne("Avec "+str(best)+" points")
    Affichages.afficherligne("")
    for i in range(len(nom)):
        Affichages.afficherligne("Pseudo "+str(i+1)+": "+nom[i])
    print("└"+(long-2)*"─"+"┘")

    for i in range(len(meilleur)):
        lplayer.pop(meilleur[i]-val)
        val=val+1
   
    return lplayer

def AfficherBestScoredevinette(lplayer:list[joueur],position:int)->list[joueur]:
    """Fonction qui tout les meilleurs d'une liste et les retire à celle-ci (pour le jeu de l'allumette)

    Args:
        list[joueur] correspond à la liste à afficher
        position:int correspond à la position de ce score dans le classement

    Return:
        retourne la liste en ayant enlevé le meilleur score (tous si il y en a plusieurs)
    """

    best:int
    nom:list[str]
    i:int
    meilleur:list[int]
    val:int
    long:int

    long = os.get_terminal_size().columns -1
    best=0
    nom=[]
    meilleur=[]
    val=0
    for i in range(len(lplayer)):
        if best ==  lplayer[i].resultat.devinette:
            nom.append(lplayer[i].pseudo)
            meilleur.append(i)
        elif best < lplayer[i].resultat.devinette:
            best=lplayer[i].resultat.devinette
            nom=[]
            meilleur=[]
            meilleur.append(i)
            nom.append(lplayer[i].pseudo)

    print("┌"+(long-2)*"─"+"┐")
    Affichages.afficherligne("En position "+str(position))
    Affichages.afficherligne("Avec "+str(best)+" points")
    Affichages.afficherligne("")
    for i in range(len(nom)):
        Affichages.afficherligne("Pseudo "+str(i+1)+": "+nom[i])
    print("└"+(long-2)*"─"+"┘")

    for i in range(len(meilleur)):
        lplayer.pop(meilleur[i]-val)
        val=val+1
   
    return lplayer

def AfficherBestScoremorpion(lplayer:list[joueur],position:int)->list[joueur]:
    """Fonction qui tout les meilleurs d'une liste et les retire à celle-ci (pour le jeu de l'allumette)

    Args:
        list[joueur] correspond à la liste à afficher
        position:int correspond à la position de ce score dans le classement

    Return:
        retourne la liste en ayant enlevé le meilleur score (tous si il y en a plusieurs)
    """

    best:int
    nom:list[str]
    i:int
    meilleur:list[int]
    val:int
    long:int

    long = os.get_terminal_size().columns -1
    best=0
    nom=[]
    meilleur=[]
    val=0
    for i in range(len(lplayer)):
        if best ==  lplayer[i].resultat.morpion:
            nom.append(lplayer[i].pseudo)
            meilleur.append(i)
        elif best < lplayer[i].resultat.morpion:
            best=lplayer[i].resultat.morpion
            nom=[]
            meilleur=[]
            meilleur.append(i)
            nom.append(lplayer[i].pseudo)
    print("┌"+(long-2)*"─"+"┐")
    Affichages.afficherligne("En position "+str(position))
    Affichages.afficherligne("Avec "+str(best)+" points")
    Affichages.afficherligne("")
    for i in range(len(nom)):
        Affichages.afficherligne("Pseudo "+str(i+1)+": "+nom[i])
    print("└"+(long-2)*"─"+"┘")

    for i in range(len(meilleur)):
        lplayer.pop(meilleur[i]-val)
        val=val+1
   
    return lplayer



def classement(lplayer:list[joueur],choix:int):
    """Procedure qui affiche le classement de tout les joueur d'une liste de jouer selon le jeu choisis

    Args:
        list[player] correspond à la liste des joueurs à afficher
        choix:int correspond au choix du jeu

    """
    Maliste:list[joueur] #Correspond à une copie de listjoueur car on doit la modifier
    i:int #Correspond à la position dans le classement
    j:int
        
    Maliste=[]
    i=0
    j=0

    for j in range(len(lplayer)): #ici on affecte lplayer à Malist car on ne peut pas le faire avec un =
        Maliste.append(lplayer[j])

    if choix==1:
        i=1
        while len(Maliste)>0: #                               | Tant que Maliste n'est pas vide
            Maliste=AfficherBestScoredevinette(Maliste,i) #   | On affiche tout les meilleur score
            i=i+1 #                                           | et leur position dans le classement

    if choix==2:
        i=1
        while len(Maliste)>0:
            Maliste=AfficherBestScoreAllumettes(Maliste,i)
            i=i+1

    if choix==3:
        i=1
        while len(Maliste)>0:
            Maliste=AfficherBestScoremorpion(Maliste,i)
            i=i+1

    if choix==4:
        i=1
        while len(Maliste)>0:
            Maliste=AfficherBestScoreP4(Maliste,i)
            i=i+1


if __name__=="__main__":
    choix : int 
    TabDeJeu:list[list[int]]
    commence : int #correspond à qui commence pour le jeu de la devinette

    listjoueur:list[joueur]
    player1:joueur
    player2:joueur

    ou:list[int]

    gagnant:int

    listjoueur=getlistjoueur()
    player1=creerjoueur(listjoueur) #   Creation des joueurs
    player2=creerjoueur(listjoueur) #

    gagnant=0

    listjoueur.append(player1)#     Ajout des joueurs à la listjoueur
    listjoueur.append(player2)#
    listjoueur=lirescore2liste(listjoueur) #suppretion des doublons dans la liste des joueurs
    commence=-1

    Affichages.affichermenu()
    choix=Affichages.saisirchoix()
    while choix!=6 : #6 étant la valeur pour quitter le programme
        if choix==1:
            #jeu de la devinette
            gagnant=0
            commence=Affichages.SaisirCtrlEntierBorne("Saisir 1 pour que "+player1.pseudo+" fasse deviner son nombre sinon saisir 2 pour que "+player2.pseudo+" fasse deviner son nombre",1,2,"Merci de saisir 1 ou 2")
            if commence==1:
                gagnant=Devinette.devinette(player1.pseudo,player2.pseudo)
                gagnant=1-gagnant#on inverse gagnant car on a inversé les arguments au dessus       
            if commence==2:
                gagnant=Devinette.devinette(player2.pseudo,player1.pseudo)
            if gagnant != -1:
                listjoueur[gagnant].resultat.devinette=listjoueur[gagnant].resultat.devinette+1
            else:
                Affichages.fonctionafficher("Erreur de jeu")

        elif choix ==2:
            #jeu de l'allumette
            gagnant=Allumettes.partieAllumettes(15,player1.pseudo,player2.pseudo)#15 correspond au nombre d'allumettes en début de partie

            listjoueur[gagnant].resultat.allumettes=listjoueur[gagnant].resultat.allumettes+1

            if gagnant ==0:
                Affichages.fonctionafficher("Le joueur est gagnant est : "+player1.pseudo)
            elif gagnant ==1:
                Affichages.fonctionafficher("Le joueur est gagnant est : "+player2.pseudo)


        elif choix ==3:
            #jeu du morpion
            TabDeJeu=[
            [0,0,0],
            [0,0,0],
            [0,0,0]]

            gagnant=Morpion.partie_morpion(TabDeJeu,player1.pseudo,player2.pseudo)
            if gagnant != -1:
                listjoueur[1-gagnant].resultat.morpion=listjoueur[1-gagnant].resultat.morpion+1
           
            if gagnant ==0:
                Affichages.fonctionafficher("Le joueur est gagnant est : "+player1.pseudo)
            elif gagnant ==1:
                Affichages.fonctionafficher("Le joueur est gagnant est : "+player2.pseudo)

        elif choix == 4:
            #jeu du puissance 4
            gagnant=0# ↓ ↓ ↓ ↓ ↓ ↓ ↓ correspond à une colonne 
            TabDeJeu=[[0,0,0,0,0,0,0],
                        [0,0,0,0,0,0,0],
                        [0,0,0,0,0,0,0],
                        [0,0,0,0,0,0,0],
                        [0,0,0,0,0,0,0],
                        [0,0,0,0,0,0,0]]
            ou=[]#sert à savoir on a placer le dernier pion
            gagnant=puissance4.jeux(TabDeJeu,player1.pseudo,player2.pseudo,ou)

            gagnant=1-gagnant
            if gagnant != -1:
                listjoueur[gagnant].resultat.puissance4=listjoueur[gagnant].resultat.puissance4+1
            else:
                Affichages.fonctionafficher("Erreur de jeu")

        elif choix ==5 : # sous menu correspondant aux différents scores
            Affichages.affichermenuscore()
            choix=Affichages.saisirchoix()
            classement(listjoueur,choix)
               
        Affichages.affichermenu()
        choix=Affichages.saisirchoix()
   
    savescore(listjoueur)
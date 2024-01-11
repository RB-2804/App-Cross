#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Jan 11 16:56:54 2024

@author: llb
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Jan  4 10:58:26 2024

@author: Sania_Mattan
"""

"""
Created on Mon Oct 23 14:36:32 2023

@author: Sania_Mattan
"""

import pygame
import csv
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import sqlite3
import qrcode

# screen window 
pygame.init()
largeur = 1280
longueur = 720
screen = pygame.display.set_mode((largeur, longueur))
pygame.display.set_caption('App pour le Cross')

# background color 
bckgr_color = (103, 146, 149)
#pygame.display.flip()


# colors 
noir = (0, 0, 0)
blanc = (255, 255, 255)
gris = (178, 196, 196)
gris_fonce = (87, 111, 112)
gris2 = (245, 245, 245)

# coordonées des boutons 
bt_accueil = [0, 0, 200, 50]
bt_inscriptions = [200, 0, 200, 50]
bt_resultarrival = [ 400, 0, 200, 50]
bt_classements = [ 600, 0, 200, 50]


#etat des fenetre
accueil_sc = 'accueil'
inscriptions_sc = 'inscriptions'
depart_sc = 'arrivees'
course_sc = 'course'

def remplissage_table_eleves():
    db = "BDD.db"

    with open(csv_file, 'r') as f:
        reader = csv.reader(f, delimiter=';')
        liste = list(reader)

    conn = sqlite3.connect(db)

    cur = conn.cursor()
    cur.execute("SELECT nom FROM eleves ;")

    for i in range(len(liste)):
        cur = conn.cursor()
        cur.execute("INSERT INTO eleves (nom, classe) VALUES (?, ?) ;", (liste[i][0], liste[i][1], ))

        conn.commit()
        cur.close()

    conn.close()

def select_csv_file():
    Tk().withdraw()
    filename = askopenfilename(filetypes=[("CSV Files", "*.csv")])
    return filename

# fonction pour creer un bouton 
def create_b(surface, x, y, largeur, hauteur, couleur_bord, texte, couleur_texte, taille_text):
    pygame.draw.rect(surface, couleur_bord, (x, y, largeur, hauteur))
    font = pygame.font.Font(None, taille_text)
    text = font.render(texte, True, couleur_texte)
    surface.blit(text, (x + largeur // 2 - text.get_width() // 2, y + hauteur // 2 - text.get_height() // 2))

# fonction pour creer une zone de texte
def create_tb(surface, x, y, largeur, hauteur, texte, couleur_texte, taille_police):
    font = pygame.font.Font(None, taille_police)
    text = font.render(texte, True, couleur_texte)  
    surface.blit(text, (x, y))

# fonction pour afficher l'ecran
def affichage (a, b, c, d):
    screen.fill(bckgr_color)
    create_b(screen, bt_accueil[0], bt_accueil[1], bt_accueil[2], bt_accueil[3], a, "Accueil", noir, 36)
    create_b(screen, bt_inscriptions[0], bt_inscriptions[1], bt_inscriptions[2], bt_inscriptions[3], b, "Inscriptions", noir, 36)
    create_b(screen, bt_resultarrival[0], bt_resultarrival[1], bt_resultarrival[2], bt_resultarrival[3], c, "Départ", noir, 36)
    create_b(screen, bt_classements[0], bt_classements[1], bt_classements[2], bt_classements[3], d, "Course", noir, 36)

def qrcode():
    id_eleves = requete("SELECT id_eleves FROM eleves")
    prenom_eleves = requete("SELECT nom FROM eleves ")

    for i in range(len(id_eleves)):
        img = qrcode.make(id_eleves[i][0])
        img.save(f"{prenom_eleves[i][0]}.png")
        i = i + 1

def requete(r):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
    curseur = connexion.cursor()

    curseur.execute(r)

    reponse = curseur.fetchall()
    connexion.close()

     return reponse

def requete_insert(r):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
    curseur = connexion.cursor()

    curseur.execute(r)

    #reponse = curseur.fetchall()
    connexion.commit()
    curseur.close()
    connexion.close()

    # return reponse

########### variables ###########
etat = accueil_sc
genre = "Choisissez une option"
coul = gris 
nom = ""
prenom = ""
classe = ""
course = ""
genre_participant = "genre"

choix = False 
choix2 = False
depart = False
insc_save = False
user_text_nom = ''
user_text_prenom = ''
user_text_classe = ''
user_text_course = ''
db = "BDD.db"

# game loop
while True :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            
            if bt_accueil[0] < mouse_x < bt_accueil[0] + bt_accueil[2] and bt_accueil[1] < mouse_y < bt_accueil[1] + bt_accueil[3]:
                etat = accueil_sc

            
            elif bt_inscriptions[0] < mouse_x < bt_inscriptions[0] + bt_inscriptions[2] and bt_inscriptions[1] < mouse_y < bt_inscriptions[1] + bt_inscriptions[3]:
                etat = inscriptions_sc

                
            elif bt_resultarrival[0] < mouse_x < bt_resultarrival[0] + bt_resultarrival[2] and bt_resultarrival[1] < mouse_y < bt_resultarrival[1] + bt_resultarrival[3]:
                etat = depart_sc

            
            elif bt_classements[0] < mouse_x < bt_classements[0] + bt_classements[2] and bt_classements[1] < mouse_y < bt_classements[1] + bt_classements[3]:
                etat = course_sc
            
            
            #menu depliant dans inscription pour choisir un genre
            if  (370 < mouse_x < 400 and 250 < mouse_y < 275) :
                choix = not choix  
            
            #menu depliant dans depart pour choisir une course
            if (375 < mouse_x < 400 and 100 < mouse_y < 125) : 
                depart = not depart 
            
            #menu dépliant dans course pour choisir le genre qui participe a la course 
            if  (525 < mouse_x < 550 and 200 < mouse_y < 225) :
                choix2 = not choix2
            
            
    
        if etat == accueil_sc : 
            
            affichage(bckgr_color, gris, gris, gris)

            #instructions 
            
            create_tb(screen, 450, 200, largeur - 200, longueur - 200, "Cross iT !", blanc, 103)


        if etat == inscriptions_sc : 
            
            affichage(gris, bckgr_color, gris, gris)

            #données nom
            create_tb(screen, 50, 100, largeur - 200, longueur - 200, "Nom :", blanc, 32)
            create_b(screen, 150, 100, 200, 25, gris, "", gris_fonce, 28)
            if user_text_nom:
                create_b(screen, 150, 100, 200, 25, gris, user_text_nom, gris_fonce, 28)
            elif nom:
                create_b(screen, 150, 100, 200, 25, gris, "Entrez un nom", gris_fonce, 28)

            active = False
            nom = True
            if 150 < mouse_x < 350 and 100 < mouse_y < 125:
                active = True
                nom = False

            if event.type == pygame.KEYDOWN and active:
                if event.key == pygame.K_BACKSPACE:
                    user_text_nom = user_text_nom[:-1]
                    nom = False
                else:
                    user_text_nom += event.unicode

            #données prénom
            create_tb(screen, 50, 150, largeur - 200, longueur - 200, "Prénom :", blanc, 32)
            create_b(screen, 150, 150, 200, 25, gris, "", gris_fonce, 28)
            if user_text_prenom:
                create_b(screen, 150, 150, 200, 25, gris, user_text_prenom , gris_fonce, 28)
            elif prenom :
                create_b(screen, 150, 150, 200, 25, gris, "Entrez un prénom", gris_fonce, 28)

            active_p = False
            prenom = True
            if 150 < mouse_x < 350 and 150 < mouse_y < 175:
                active_p = True
                prenom = False

            if event.type == pygame.KEYDOWN and active_p:
                if event.key == pygame.K_BACKSPACE:
                    user_text_prenom = user_text_prenom[:-1]
                else:
                    user_text_prenom += event.unicode


            #données classe
            create_tb(screen, 50, 200, largeur - 200, longueur - 200, "Classe :", blanc, 32)
            create_b(screen, 150, 200, 200, 25, gris, "", gris_fonce, 28)
            if user_text_classe:
                create_b(screen, 150, 200, 200, 25, gris, user_text_classe, gris_fonce, 28)
            elif classe :
                create_b(screen, 150, 200, 200, 25, gris, "Entrez une classe", gris_fonce, 28)

            active_c = False
            classe = True
            if 150 < mouse_x < 350 and 200 < mouse_y < 225:
                active_c = True
                classe = False

            if event.type == pygame.KEYDOWN and active_c:
                if event.key == pygame.K_BACKSPACE:
                    user_text_classe = user_text_classe[:-1]
                else:
                    user_text_classe += event.unicode

            #données genre
            create_tb(screen, 50, 250, largeur - 200, longueur - 200, "Genre :", blanc, 32)
            create_b(screen, 150, 250, 225, 25, coul, genre, gris_fonce, 28)
            create_b(screen, 370, 250, 25, 25, gris, "v", gris_fonce, 28)


            #menu dépliant 
            if choix :
                create_b(screen, 210, 275, 200, 25, gris, "Féminin", gris_fonce, 28)
                create_b(screen, 210, 300, 200, 25, gris, "Masculin", gris_fonce, 28)
                
                mouse_x, mouse_y = pygame.mouse.get_pos()
                
                if  210 < mouse_x < 410 and 275 < mouse_y < 300:
                    create_b(screen, 210, 275, 200, 25, blanc, "Féminin", gris_fonce, 28) #devient blanc en survolant 
                    
                    if event.type == pygame.MOUSEBUTTONDOWN : 
                        genre = "Féminin"
                        coul = blanc 
                        choix = not choix

                if 210 < mouse_x < 410 and 300 < mouse_y < 325:
                    create_b(screen, 210, 300, 200, 25, blanc, "Masculin", gris_fonce, 28) #devient blanc en survolant 
                    
                    if event.type == pygame.MOUSEBUTTONDOWN : 
                        genre = "Masculin"
                        coul = blanc 
                        choix = not choix
                
                        
                
            #bouton enregistrer
            create_b(screen, 600, 300, 225, 25, blanc, "Enregistrer", gris_fonce, 28)
            
            if 600 < mouse_x < 825 and 300 < mouse_y < 325:
                if event.type == pygame.MOUSEBUTTONDOWN : 
                    print("bkj")
                    requete("INSERT INTO eleves VALUES (1002,'raees', 'tle1');")
                    user_text_nom = ""
                    user_text_classe=""
                    
            
        
            #importer un fichier
            create_tb(screen, 0, 400, largeur - 200, longueur - 200, " --------------------------------------------------------------------------------------- ou ---------------------------------------------------------------------------------------", gris, 32)
            create_b(screen, 520, 500, 225, 25, blanc, "Importer un fichier", gris_fonce, 32)
            
            if 520 < mouse_x < 750 and 500 < mouse_y < 525 :
                csv_file = select_csv_file()

                remplissage_table_eleves()
            
            
        if etat == depart_sc : 
            
            affichage( gris, gris, bckgr_color, gris)

            create_b(screen, 50, 300, 225, 25, blanc, "Créer qrcode", gris_fonce, 28)

            if 50 < mouse_x < 275 and 300 < mouse_y < 325:
                qrcode()
            
            # CHOISIR UNE COURSE
            
            create_tb(screen, 50, 100, largeur - 200, longueur - 200, "Choisir une course :", blanc, 32)
            create_b(screen, 300, 100, 225, 25, coul, "choisir", gris_fonce, 28)
            create_b(screen, 525, 100, 25, 25, gris, "v", gris_fonce, 28)
            
            #if depart : 
                
                #for num in range ("SELECT DISTINCT course FROM course"):
                    
                #choisir la course a partir du nombre de course qu'il y a dans la BDD
        
        
        
        if etat == course_sc : 
                
            affichage(gris, gris, gris, bckgr_color)


            create_tb(screen, 50, 100, largeur - 200, longueur - 200, "Nom de la course :", blanc, 32)
            create_b(screen, 300, 100, 225, 25, gris, "", gris_fonce, 28)
            if user_text_course:
                create_b(screen, 150, 200, 200, 25, gris, user_text_classe, gris_fonce, 28)
            elif course:
                create_b(screen, 300, 100, 225, 25, gris, "nom", gris_fonce, 28)

            active_co = False
            course = True
            if 300 < mouse_x < 525 and 100 < mouse_y < 125:
                active_co = True
                course = False

            if event.type == pygame.KEYDOWN and active_co:
                if event.key == pygame.K_BACKSPACE:
                    user_text_course = user_text_course[:-1]
                else:
                    user_text_course += event.unicode
            
            create_tb(screen, 50, 150, largeur - 200, longueur - 200, "Classe participante :", blanc, 32)
            create_b(screen, 300, 150, 225, 25, gris, "classe", gris_fonce, 28)
            
            classe_participant = ""
            

            
            create_tb(screen, 50, 200, largeur - 200, longueur - 200, "Genre participante :", blanc, 32)
            create_b(screen, 300, 200, 225, 25, coul, genre_participant, gris_fonce, 28)
            create_b(screen, 525, 200, 25, 25, gris, "v", gris_fonce, 28)
            
            
        
            #menu dépliant 
            if choix2 :
                create_b(screen, 350, 225, 200, 25, gris, "Féminin", gris_fonce, 28)
                create_b(screen, 350, 250, 200, 25, gris, "Masculin", gris_fonce, 28)
                
                mouse_x, mouse_y = pygame.mouse.get_pos()
                
                if  350 < mouse_x < 550 and 225 < mouse_y < 250:
                    create_b(screen, 350, 225, 200, 25, blanc, "Féminin", gris_fonce, 28) #devient blanc en survolant 
                    
                    if event.type == pygame.MOUSEBUTTONDOWN : 
                        genre_participant = "Féminin"
                        coul = blanc 
                        choix2 = not choix2

                if 350 < mouse_x < 550 and 250 < mouse_y < 275:
                    create_b(screen, 350, 250, 200, 25, blanc, "Masculin", gris_fonce, 28) #devient blanc en survolant 
                    
                    if event.type == pygame.MOUSEBUTTONDOWN : 
                        genre_participant = "Masculin"
                        coul = blanc 
                        choix2 = not choix2



    pygame.display.update()

pygame.quit()

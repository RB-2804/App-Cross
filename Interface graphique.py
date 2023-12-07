"""
Created on Mon Oct 23 14:36:32 2023

@author: Sania_Mattan
"""

import pygame


# screen window 
pygame.init()
largeur = 1280
longueur = 720
screen = pygame.display.set_mode((largeur, longueur))
pygame.display.set_caption('App pour le Cross')

# background color 
bckgr_color = (103, 146, 149)
screen.fill(bckgr_color)
pygame.display.flip()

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

"""
 #chrono de depart de course 
def chrono():
     global tps
     clock = pygame.time.Clock()
     font = pygame.freetype.SysFont(None, 34)
     font.origin = True

     running = False
     depart_ticks = 0
     tps = 0

     while True:
         for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 pygame.quit()
                 return
             elif event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_SPACE:
                     running = not running
                     if running:
                         depart_ticks = pygame.time.get_ticks() - tps
                 if event.key == pygame.K_r and running != True:
                     running = False
                     depart_ticks = 0
                     tps = 0
         if running:
             ticks = pygame.time.get_ticks() - depart_ticks
             tps = ticks
         else:
             ticks = tps

         millis = ticks % 1000
         seconds = int(ticks / 1000 % 60)
         minutes = int(ticks / 60000 % 24)
         chrono = '{minutes:02d}:{seconds:02d}:{millis:02d}'.format(minutes=minutes, millis=millis, seconds=seconds)
         font.render_to(screen, (100, 100), chrono, pygame.Color('black'))
         pygame.display.update()
         clock.tick(60)

"""

###########variables 
etat = accueil_sc
choix = False 
genre = "Choisissez une option"
insc_save = False 
coul = gris 
nom = ""
prenom = ""
classe = ""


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
            
            
            #menu depliant dans inscription 
            if  (375 < mouse_x < 400 and 250 < mouse_y < 275) :
                choix = not choix 
                

    
        if etat == accueil_sc : 
            
            screen.fill(bckgr_color)
            
            #boutons 
            create_b(screen, bt_accueil[0], bt_accueil[1], bt_accueil[2], bt_accueil[3], bckgr_color, "Accueil", noir, 36)
            create_b(screen, bt_inscriptions[0], bt_inscriptions[1], bt_inscriptions[2], bt_inscriptions[3], gris, "Inscriptions", noir, 36)
            create_b(screen, bt_resultarrival[0], bt_resultarrival[1], bt_resultarrival[2], bt_resultarrival[3], gris, "Départ", noir, 36)
            create_b(screen, bt_classements[0], bt_classements[1], bt_classements[2], bt_classements[3], gris, "Course", noir, 36)

            #instructions 
            
            create_tb(screen, 100, 100, largeur - 200, longueur - 200, "Bienvenue sur notre application", blanc, 32)
            
            #pygame.display.update()




        elif etat == inscriptions_sc : 
            
            screen.fill(bckgr_color)
            
            #boutons
            create_b(screen, bt_accueil[0], bt_accueil[1], bt_accueil[2], bt_accueil[3], gris, "Accueil", noir, 36)
            create_b(screen, bt_inscriptions[0], bt_inscriptions[1], bt_inscriptions[2], bt_inscriptions[3], bckgr_color, "Inscriptions", noir, 36)
            create_b(screen, bt_resultarrival[0], bt_resultarrival[1], bt_resultarrival[2], bt_resultarrival[3], gris, "Départ", noir, 36)
            create_b(screen, bt_classements[0], bt_classements[1], bt_classements[2], bt_classements[3], gris, "Course", noir, 36)
           
            #données nom
            create_tb(screen, 50, 100, largeur - 200, longueur - 200, "Nom :", blanc, 32)
            nom = create_b(screen, 150, 100, 200, 25, gris, "Entrez un nom", gris_fonce, 28)
            
            user_text_nom = ''
            
            #données prénom
            create_tb(screen, 50, 150, largeur - 200, longueur - 200, "Prénom :", blanc, 32)
            create_b(screen, 150, 150, 200, 25, gris, "Entrez un prénom", gris_fonce, 28)
            
            #données classe
            create_tb(screen, 50, 200, largeur - 200, longueur - 200, "Classe :", blanc, 32)
            create_b(screen, 150, 200, 200, 25, gris, "Entrez une classe", gris_fonce, 28)
            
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
            create_b(screen, 600, 320, 225, 25, blanc, "Enregistrer", gris_fonce, 28)
            
            if 600 < mouse_x < 875 and 320 < mouse_y < 345:
                if event.type == pygame.MOUSEBUTTONDOWN : 
                    insc_save = True
                    
                    if insc_save: 
                        nom = ""
                        prenom = ""
                        classe = ""
                        genre = "Choisissez une option"
                        coul = gris 
            
            
           
            #pygame.display.update()
            
            
        elif etat == depart_sc : 
            
            screen.fill(bckgr_color)
            
            #boutons
            create_b(screen, bt_accueil[0], bt_accueil[1], bt_accueil[2], bt_accueil[3], gris, "Accueil", noir, 36)
            create_b(screen, bt_inscriptions[0], bt_inscriptions[1], bt_inscriptions[2], bt_inscriptions[3], gris, "Inscriptions", noir, 36)
            create_b(screen, bt_resultarrival[0], bt_resultarrival[1], bt_resultarrival[2], bt_resultarrival[3], bckgr_color, "Départ", noir, 36)
            create_b(screen, bt_classements[0], bt_classements[1], bt_classements[2], bt_classements[3], gris, "Course", noir, 36)
            
            
            clock = pygame.time.Clock()
            font = pygame.freetype.SysFont(None, 34)
            font.origin = True

            running = False
            depart_ticks = 0
            tps = 0
                        
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    running = not running
                    if running:
                        depart_ticks = pygame.time.get_ticks() - tps
                    if event.key == pygame.K_r and running != True:
                        running = False
                        depart_ticks = 0
                        tps = 0
            if running:
                ticks = pygame.time.get_ticks() - depart_ticks
                tps = ticks
            else:
                ticks = tps

            millis = ticks % 1000
            seconds = int(ticks / 1000 % 60)
            minutes = int(ticks / 60000 % 24)
            chrono = '{minutes:02d}:{seconds:02d}:{millis:02d}'.format(minutes=minutes, millis=millis, seconds=seconds)
            font.render_to(screen, (100, 100), chrono, pygame.Color('black'))
            clock.tick(60)
            
            
        
        
        
        elif etat == course_sc : 
                
            screen.fill(bckgr_color)
            
            #boutons
            create_b(screen, bt_accueil[0], bt_accueil[1], bt_accueil[2], bt_accueil[3], gris, "Accueil", noir, 36)
            create_b(screen, bt_inscriptions[0], bt_inscriptions[1], bt_inscriptions[2], bt_inscriptions[3], gris, "Inscriptions", noir, 36)
            create_b(screen, bt_resultarrival[0], bt_resultarrival[1], bt_resultarrival[2], bt_resultarrival[3], gris, "Départ", noir, 36)
            create_b(screen, bt_classements[0], bt_classements[1], bt_classements[2], bt_classements[3], bckgr_color, "Course", noir, 36)
            
            #pygame.display.update()

    pygame.display.update()

pygame.quit()

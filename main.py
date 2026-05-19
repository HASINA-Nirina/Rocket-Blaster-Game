import pygame
from game import Game
pygame.init()


SCREEN_WIDHT = 1400
SCREEN_HEIGHT = 760




# generer la fenetre de notre jeu
pygame.display.set_caption("Rocket Blaster")
screen = pygame.display.set_mode((SCREEN_WIDHT,SCREEN_HEIGHT), pygame.RESIZABLE)

# chargement du fond
background = pygame.image.load('assets/bg.JPG').convert()
background = pygame.transform.scale(background , (SCREEN_WIDHT, SCREEN_HEIGHT))

# position du fond
bg_y1= 0
bg_y2= -SCREEN_HEIGHT
scroll_speed = 3

#importer charger notre baniére
banner = pygame.image.load('assets/banner.png')
banner = pygame.transform.scale(banner, (SCREEN_WIDHT,SCREEN_HEIGHT))

#import de button pour lancer le jeu
play_button = pygame.image.load('assets/play_button.png')
play_button =pygame.transform.scale(play_button,(470,100))
play_button_rect = play_button.get_rect()
play_button_rect.x = 730
play_button_rect.y = 500

#générer notre jeu
game = Game()





running = True

# ****************   ***  *************
# ****************   ***  *************
# ****************   ***  *************
# ****************   ***  *************
# boucle principale

while running:
  screen.fill((0,0,0))
      
    
  # défilement du fond
  bg_y1 += scroll_speed / 10
  bg_y2 += scroll_speed / 10
  
  # Réinitialiser les positions pour boucle infinie
  if bg_y1 >= SCREEN_HEIGHT:
    bg_y1 = -SCREEN_HEIGHT
  if bg_y2 >= SCREEN_HEIGHT:
    bg_y2 = -SCREEN_HEIGHT
  
  # afficher les deux images du fond
  screen.blit(background,(0, bg_y1))
  screen.blit(background,(0, bg_y2))
   
  #verifier si notre jeu a commencé ou non
  if game.is_playing:
    # declencher les instructions de la partie
    game.update(screen)
  #verifier si notre jeu n'a pas commencé
  else:
    # ajouter mon écran d'acceuil
    screen.blit(banner, (0,0))
    screen.blit(play_button,play_button_rect)
    
    
    
  # mettre à jour l'écran
  pygame.display.flip()
  
  
  
  # Gestion des événements
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    
    # detecter si un joueur lache une touche du clavier
    elif event.type == pygame.KEYDOWN:
      game.pressed[event.key] = True
      
      # detecter si la touche espace est enclenchée pour lancer notre bullet
      if event.key  == pygame.K_SPACE:
        if game.is_playing:
          game.rocket.launch_bullet()
        else:
          # mettre le jeu en mode lancer
          game.start()
          #jouer le son
          game.sound_manager.play('click')
        
    
    elif event.type == pygame.KEYUP:
      game.pressed[event.key] = False
      
    elif event.type == pygame.MOUSEBUTTONDOWN:
      #vérification si la souris est en collision avec le bouton play
      if play_button_rect.collidepoint(event.pos):
        # mettre le jeu en mode lancer
        game.start()
        #jouer le son
        game.sound_manager.play('click')
      
  
  pygame.display.update()
  
# Arrêt propre
pygame.quit()

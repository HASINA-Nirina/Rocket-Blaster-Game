import pygame
from steroite import Steroite

# créer ube classe pour gérer l'evenement de stéroide
class SteroiteEvent:
  def __init__(self, game):
    self.game = game
    self.percent = 0
    self.precent_speed = 5
    self.fall_mode = False
    
    #definir un groupe de sprite pour stocker nos stéroides
    self.all_steroite = pygame.sprite.Group()
    
  def add_percent(self):
    self.percent += self.precent_speed /100
    
  def is_full_loaded(self):
    return self.percent >=100
  
  def reset_percent(self):
    print(self.game.niveau)
    self.percent = 0
    self.game.niveau += 1
    
  def steroite_fall(self):
    #boucle pour les valeurs entre 1 et 8
    for i in range(1, 9+self.game.niveau):
        
      #apparaitre premiere steroite
      self.all_steroite.add(Steroite(self))
    
  def attempt_fall(self):
    #la jauge d'evenement est totalement chargé
    if self.is_full_loaded() and len(self.game.all_enemy) == 0:
      print('stéroides tombées ')
      self.steroite_fall()
      self.fall_mode = True #activer l'evenement
      self.game.spawn_boss()
      
  def update_bar(self, surface):
    #ajouter du pourcentage à la bare
    self.add_percent()
    # barre noire( en arriere plan)
    
   
    
    # pygame.draw.rect(surface, (0,0,0),[
    #   0, #l'axe des x
    #   surface.get_height() - 20, #l'axe des y
    #   surface.get_width(), #longueur de la barre
    #   10 #epaisseur de la barre
    # ])
    # # barre rouge (jauge d'event)
    # pygame.draw.rect(surface, (187,11,11),[
    #   0, #l'axe des x
    #   surface.get_height() - 20, #l'axe des y
    #   (surface.get_width() / 100)* self.percent, #longueur de la barre
    #   10 #epaisseur de la barre
    # ])
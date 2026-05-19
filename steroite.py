import pygame
import random
from sounds import SoundManager

class Steroite(pygame.sprite.Sprite):
  
  def __init__(self, steroite_event):
    super().__init__()
    self.image = pygame.image.load('assets/wavy.png')
    self.attack = 20
    self.image = pygame.transform.scale(self.image, (120, 80))
    self.steroite_event = steroite_event
    self.rect = self.image.get_rect()
    self.velocity = random.randint(3,5)
    self.rect.x = random.randint(20, 1360)
    self.rect.y = - random.randint(-10, 390)
    
    self.sound_manager = SoundManager()
    
    
  def fall(self):
    self.rect.y += self.velocity
    
    # s'il sort de l'écran
    if self.rect.y >= 760:
      self.remove()
      #s'il n'y a plus de stéroide
      if len(self.steroite_event.all_steroite)==0:
        # l'événement est fini
        self.steroite_event.reset_percent()
        self.steroite_event.fall_mode = False
        
    if self.steroite_event.game.check_collision(
      self, self.steroite_event.game.all_rocket
    ):
      print('joueur touché par le stéroide ')
      self.remove()
      # subir le point de vie du joueur
      self.steroite_event.game.rocket.damage(self.attack)
      # gerer le son
      self.sound_manager.play('touch')
      
      
    
  def remove(self):
    self.steroite_event.all_steroite.remove(self)
    
    # verifier si le nombre de steroide est 0
    if len(self.steroite_event.all_steroite) == 0:
      # l'evenement est fini
      self.steroite_event.reset_percent()
      #apparaitre 4 enemi 
      for i in range (2 + self.steroite_event.game.niveau):
        self.steroite_event.game.spawn_enemy()
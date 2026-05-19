import pygame
from bullet import Bullet
from sounds import SoundManager

screen = pygame.display.set_mode((1400,760))

class Rocket(pygame.sprite.Sprite):
  def __init__(self, game):
    super().__init__()
    self.game = game
    self.health = 100
    self.max_health = 100
    self.attack = 20
    self.velocity= 2
    self.all_bullet = pygame.sprite.Group()
    self.image = pygame.image.load('assets/player.png')
    self.image = pygame.transform.scale(self.image, (120, 120))
    self.rect = self.image.get_rect()
    self.rect.x= screen.get_width()/2
    self.rect.y= 620
    
    self.sound_manager = SoundManager()
    
    
    
  def move_right(self):
     # si le joueur n'est pas en collision avec les énemies
    if not self.game.check_collision(self, self.game.all_enemy):
      self.rect.x += self.velocity
  
  def move_top(self):
    # si le joueur n'est pas en collision avec les énemies
    if not self.game.check_collision(self, self.game.all_enemy):
      self.rect.y -= self.velocity
  
  def move_bottom(self):
    self.rect.y += self.velocity
    
  def move_left(self):
     # si le joueur n'est pas en collision avec les énemies
    if not self.game.check_collision(self, self.game.all_enemy):
      self.rect.x -= self.velocity
      
  def update_health_bar(self, surface):
    # déssine notre barre de vie
    pygame.draw.rect(surface, (60 ,63 ,60), [self.rect.x + 10,self.rect.y + 125 ,self.max_health ,3])
    pygame.draw.rect(surface, (111,210,46), [self.rect.x + 10,self.rect.y + 125 ,self.health ,3])
    
  def damage(self, amount):
     # infliger les degats
    if self.health -  amount > amount:
      self.health -= amount
      
    else:
      #si le joueur n'a plus de points de vie
      self.game.game_over()
    
    
  def launch_bullet(self):
    self.all_bullet.add(Bullet(self))
    #gerer le son
    self.sound_manager.play('tir')
    
    
    
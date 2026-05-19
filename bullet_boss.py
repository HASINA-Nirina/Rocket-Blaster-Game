import pygame
from sounds import SoundManager

class Bullet_boss(pygame.sprite.Sprite):
  def __init__(self, boss, x=None, y=None):
    super().__init__()
    self.velocity=0.5
    self.boss= boss
    self.image = pygame.image.load('assets/bullet_boss.png')
    self.image = pygame.transform.scale(self.image, (120, 70))
    self.image = pygame.transform.rotate(self.image, 90)
    self.rect = self.image.get_rect()
    self.rect.x = boss.rect.x + 17
    self.rect.y= boss.rect.y + 170
    
    
    # Position personnalisée (tir gauche ou droit)
    if x is not None and y is not None:
      self.rect.x = x
      self.rect.y = y
    else:
      # Par défaut au centre
      self.rect.x = boss.rect.x + 17
      self.rect.y = boss.rect.y + 170
    
    
    self.pos_y = float(self.rect.y)
    
    self.sound_manager = SoundManager()
    
  
  def remove(self):
    self.boss.all_bullet_boss.remove(self)
    
  def move(self):
    self.pos_y += self.velocity
    self.rect.y = int(self.pos_y)
    
    # verifier si le bullet entre en collision avec le rocket
    for rocket in self.boss.game.check_collision(self, self.boss.game.all_rocket):
      # supprimer les bullets 
      self.remove()
      # infliger des degats
      rocket.damage(self.boss.attack)
      #gerer le son 
      self.sound_manager.play('touch')
    
    # verifier si le bullet sort de l'écran
    if self.rect.y > 720:
      self.remove()
      
  def update(self):
    self.move()
    
import pygame
from sounds import SoundManager

class Bullet_enemy(pygame.sprite.Sprite):
  def __init__(self, enemy):
    super().__init__()
    self.velocity=0.5
    self.enemy= enemy
    self.image = pygame.image.load('assets/bullet.png')
    self.image = pygame.transform.scale(self.image, (22, 22))
    self.image = pygame.transform.rotate(self.image, 180)
    self.rect = self.image.get_rect()
    self.rect.x = enemy.rect.x + 28
    self.rect.y= enemy.rect.y + 72
    self.pos_y = float(self.rect.y)
    
    self.sound_manager = SoundManager()
    
  
  def remove(self):
    self.enemy.all_bullet_enemy.remove(self)
    
  def move(self):
    self.pos_y += self.velocity
    self.rect.y = int(self.pos_y)
    
    # verifier si le bullet entre en collision avec le rocket
    for rocket in self.enemy.game.check_collision(self, self.enemy.game.all_rocket):
      # supprimer les bullets 
      self.remove()
      # infliger des degats
      rocket.damage(self.enemy.attack)
      #gerer le son 
      self.sound_manager.play('touch')
    
    # verifier si le bullet sort de l'écran
    if self.rect.y > 720:
      self.remove()
      
  def update(self):
    self.move()
    
import pygame

class Bullet(pygame.sprite.Sprite):
  def __init__(self, rocket):
    super().__init__()
    self.velocity=2
    self.rocket= rocket
    self.image = pygame.image.load('assets/bullet.png')
    self.image = pygame.transform.scale(self.image, (30, 30))
    self.rect = self.image.get_rect()
    self.rect.x = rocket.rect.x + 45
    self.rect.y= rocket.rect.y - 20
  
  def remove(self):
    self.rocket.all_bullet.remove(self)
    
  def move(self):
    self.rect.y -= 3
    
    # verifier si le bullet entre en collision avec l'enemie
    for enemy in self.rocket.game.check_collision(self, self.rocket.game.all_enemy):
      # supprimer les bullets 
      self.remove()
      # infliger des degats
      enemy.damage(self.rocket.attack)
      
    # verifier si le bullet entre en collision avec le boss
    for boss in self.rocket.game.check_collision(self, self.rocket.game.all_boss):
      # supprimer les bullets 
      self.remove()
      # infliger des degats
      boss.damage(7)
    
    # verifier si le bullet sort de l'écran
    if self.rect.y < 0:
      self.remove()
    
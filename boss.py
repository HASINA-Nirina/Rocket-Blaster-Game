import pygame
import random
from bullet_boss import Bullet_boss




class Boss(pygame.sprite.Sprite):
  def __init__(self,game):
    super().__init__()
    self.game = game
    self.health = 300
    self.max_health = 300
    self.attack = 25
    self.all_bullet_boss = pygame.sprite.Group()
    
    
    self.image = pygame.image.load('assets/boss.png').convert_alpha()
    self.image = pygame.transform.scale(self.image, (320, 200))
    self.rect = self.image.get_rect()  
    self.rect.x =  random.randint(500,800)
    self.rect.y =  - 800
    self.pos_x = float(self.rect.x)
    
    self.initial_x= self.rect.x
    self.horizontal_velocity = random.choice([-0.5,0.5])
    
    self.launch_timer = 0
    self.launch_delay = random.randint(360,720)
    
    
    
    self.velocity = 1
    self.move_timer = 0
    self.move_delay = random.randint(2,4)
    
  def damage(self, amount):
    # infliger les degats
    self.health -= amount
      
    
    # verifier si son nouveau nombre de points de vie est infirieur ou égal à 0
    if self.health <= 0:
      # supprimer 
      self.health = self.max_health
      self.remove()
      
      
      # ajouter le nombre de score 
      self.game.score += 100
      
      #si la barre d'evenement est chargé max
      if self.game.steroite_event.is_full_loaded():
        self.game.all_boss.remove(self)
        
        #appel de la méthode pour tomber la pluie
        self.game.steroite_event.attempt_fall()
      
    
  def update_health_bar(self, surface):
    # déssine notre barre de vie
    pygame.draw.rect(surface, (60 ,63 ,60), [self.rect.x + 5,self.rect.y ,self.max_health ,3])
    pygame.draw.rect(surface, (111,210,46), [self.rect.x + 5,self.rect.y ,self.health ,3])
    
    
    
  def remove(self):
    self.game.all_enemy.remove(self)
    
  def forward(self):
    # s'il n'a pas de collision 
    if not self.game.check_collision(self, self.game.all_rocket):
      self.move_timer +=1
      # verifier si le boss sort de l'écran
      if self.rect.y < 120:
        if self.move_timer >= self.move_delay:
          self.rect.y += self.velocity
          self.move_timer=0 
        
      
        
    #deplacement horizontal limité
    self.pos_x += self.horizontal_velocity
    self.rect.x = int(self.pos_x)
    if self.rect.x > self.initial_x + 500 or self.rect.x < self.initial_x - 500:
      self.horizontal_velocity *= -1
      
    # verifier si l'enemie entre en collision avec le rocket
    for rocket in self.game.check_collision(self, self.game.all_rocket):
      # supprimer les enemies 
      self.remove()
      self.game.spawn_boss()
      # infliger des degats
      rocket.damage(self.attack)
      # gerer le son
      
  
  def auto_shoot(self):
    self.launch_timer+= 1
    if self.launch_timer >= self.launch_delay:
      if self.rect.y < 350:
        self.launch_bullet_boss()
        self.launch_timer = 0
        self.launch_delay = random.randint(360,720)
        
  def launch_bullet_boss(self):
    if self.rect.y > 0:
        # Coordonnées des deux mains (ajuste les valeurs selon ton image)
        left_bullet_x = self.rect.x + 50     # main gauche
        right_bullet_x = self.rect.x + 240   # main droite
        bullet_y = self.rect.y + 170         # même hauteur pour les deux

        self.all_bullet_boss.add(Bullet_boss(self, left_bullet_x, bullet_y))
        self.all_bullet_boss.add(Bullet_boss(self, right_bullet_x, bullet_y))
        print("boss tir (2 balles)")
    
  def update(self):
    self.forward()
    self.auto_shoot()
    self.all_bullet_boss.update()
    
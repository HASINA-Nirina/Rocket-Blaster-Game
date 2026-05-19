import pygame
import random
from bullet_enemy import Bullet_enemy
from sounds import SoundManager



class Enemy(pygame.sprite.Sprite):
  def __init__(self,game):
    super().__init__()
    self.game = game
    self.health = 100
    self.max_health = 100
    self.attack = 10
    self.all_bullet_enemy = pygame.sprite.Group()
    
    
    self.image = pygame.image.load('assets/alien.png').convert_alpha()
    self.image = pygame.transform.scale(self.image, (80, 80))
    self.image = pygame.transform.rotate(self.image, 180)
    self.rect = self.image.get_rect()  
    self.rect.x = + random.randint(0,1400)
    self.rect.y = + random.randint(-380,-30)
    self.pos_x = float(self.rect.x)
    
    self.initial_x= self.rect.x
    self.horizontal_velocity = random.choice([-0.5,0.5])
    
    self.launch_timer = 0
    self.launch_delay = random.randint(360,720)
    
    self.sound_manager = SoundManager()
    


    # self.launch_bullet_enemy()
    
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
      self.rect.x = 0 + random.randint(0,1320)
      self.rect.y = 0 + random.randint(-380,-30)
      
      # ajouter le nombre de score 
      self.game.score += 20
      
      #si la barre d'evenement est chargé max
      if self.game.steroite_event.is_full_loaded():
        self.game.all_enemy.remove(self)
        
        #appel de la méthode pour tomber la pluie
        self.game.steroite_event.attempt_fall()
      
    
  def update_health_bar(self, surface):
    # déssine notre barre de vie
    pygame.draw.rect(surface, (60 ,63 ,60), [self.rect.x + 10,self.rect.y - 10 ,self.max_health - 40,3])
    pygame.draw.rect(surface, (111,210,46), [self.rect.x + 10,self.rect.y - 10 ,self.health - 40,3])
    
    
    
  def remove(self):
    self.game.all_enemy.remove(self)
    
  def forward(self):
    # s'il n'a pas de collision 
    if not self.game.check_collision(self, self.game.all_rocket):
      self.move_timer +=1
      if self.move_timer >= self.move_delay:
        self.rect.y += self.velocity
        self.move_timer=0 
        
      # verifier si l'enemie sort de l'écran
      if self.rect.y > 760:
        self.remove()
        self.game.spawn_enemy()
        
    #deplacement horizontal limité
    self.pos_x += self.horizontal_velocity
    self.rect.x = int(self.pos_x)
    if self.rect.x > self.initial_x + 100 or self.rect.x < self.initial_x - 100:
      self.horizontal_velocity *= -1
      
    # verifier si l'enemie entre en collision avec le rocket
    for rocket in self.game.check_collision(self, self.game.all_rocket):
      # supprimer les enemies 
      self.remove()
      self.game.spawn_enemy()
      # infliger des degats
      rocket.damage(self.attack)
      # gerer le son
      self.sound_manager.play('touch')
      
  
  def auto_shoot(self):
    self.launch_timer+= 1
    if self.launch_timer >= self.launch_delay:
      if self.rect.y < 350:
        self.launch_bullet_enemy()
        self.launch_timer = 0
        self.launch_delay = random.randint(360,720)
        
  def launch_bullet_enemy(self):
    self.all_bullet_enemy.add(Bullet_enemy(self))
    
  def update(self):
    self.forward()
    self.auto_shoot()
    self.all_bullet_enemy.update()
    
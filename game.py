import pygame
from rocket import Rocket
from enemy import Enemy
from boss import Boss
from steroite import Steroite
from steroite_event import SteroiteEvent
from sounds import SoundManager


screen = pygame.display.set_mode((1400,760))




class Game: 
  def __init__(self):
    # définir si notre jeu a commencé ou non
    self.is_playing = False
    self.all_rocket= pygame.sprite.Group()
    self.rocket = Rocket(self)
    self.enemy = Enemy(self)
    self.boss = Boss(self)
    self.steroite = Steroite(self)
    self.all_rocket.add(self.rocket)
    
    self.score = 0
    
    self.niveau = 1
    
    # groupe des enemies
    self.all_enemy = pygame.sprite.Group()
    
    # groupe des boss
    self.all_boss = pygame.sprite.Group()
    
    
    
    #gerer les evenements
    self.steroite_event = SteroiteEvent(self)
    
    #gerer le son
    self.sound_manager = SoundManager()
    
    #groupe des stéroides 
    self.all_steroite = self.steroite_event.all_steroite
    self.pressed = {}
    
    
  def start (self):
    self.is_playing = True
    self.niveau = 1
    self.rocket.rect.x = screen.get_width()/2
    self.rocket.rect.y= 620
    for i in range(3):
      self.spawn_enemy()
    self.spawn_boss()
    
  def game_over(self):
    # remettre le jeu à neuf, retirer les ennemies , remetrre le joueur à 100 de vie , jeu ene attente
    self.all_enemy = pygame.sprite.Group()
    self.all_boss = pygame.sprite.Group()
    self.all_steroite = pygame.sprite.Group()
    self.rocket.health = self.rocket.max_health
    self.is_playing = False
    #gerer le son
    self.sound_manager.pause('click')
    self.sound_manager.sound_game_over()
       
    self.score = 0
    
    
  def update(self,screen):
    # afficher le score sur l'écran
    font = pygame.font.SysFont("monospace",32)
    score_text = font.render(f"Score : {self.score}",2, (255,255,255))
    screen.blit(score_text,(20,20))
    
    
    # appliquer l'image de notre joueur 
    screen.blit(self.rocket.image, self.rocket.rect)
    
    # actualiser la barre d'evenement
    self.steroite_event.update_bar(screen)
    
    # appliquer l'ensemble des images de groupe de bullet 
    self.rocket.all_bullet.draw(screen)
    
    # appliquer l'ensemble des images de groupe de bullet des enemies
    self.enemy.all_bullet_enemy.draw(screen)
    
    # appliquer l'ensemble des images de groupe de bullet des enemies
    self.boss.all_bullet_boss.draw(screen)
    
    #appliquer l'ensemble des images des enemies
    self.all_enemy.draw(screen)
    
    #appliquer l'ensemble des images des boss
    self.all_boss.draw(screen)
    
    #appliquer l'ensemble des images des stéroides 
    self.steroite_event.all_steroite.draw(screen)
    
    # actualiser la barre de vie du joueur
    self.rocket.update_health_bar(screen)
    
    
    # recuperer le bullet du joueur
    for bullet in self.rocket.all_bullet:
      bullet.move()
      
    # recuperer le bullet ds enemies
    for bullet_enemy in self.enemy.all_bullet_enemy:
      bullet_enemy.move()
      
    
    # recuperer les enemies de notre jeu
    for enemy in self.all_enemy:
      enemy.update()
      enemy.all_bullet_enemy.update()
      enemy.all_bullet_enemy.draw(screen)
      enemy.update_health_bar(screen)
      
    # recuperer les enemies de notre jeu
    for boss in self.all_boss:
      boss.update()
      boss.all_bullet_boss.update()
      boss.all_bullet_boss.draw(screen)
      boss.update_health_bar(screen)
      
    #recuperer les stéroides 
    for steroite in self.all_steroite:
      steroite.fall()
      
 
    # verifier le deplacement du joueur
    if self.pressed.get(pygame.K_RIGHT) and self.rocket.rect.x + self.rocket.rect.width < screen.get_width():
      self.rocket.move_right()
    elif self.pressed.get(pygame.K_LEFT) and self.rocket.rect.x > 0:
      self.rocket.move_left()
    elif self.pressed.get(pygame.K_UP) and self.rocket.rect.y > 0:
      self.rocket.move_top()
    elif self.pressed.get(pygame.K_DOWN) and self.rocket.rect.y + self.rocket.rect.height < screen.get_height():
      self.rocket.move_bottom()
        
      
  def check_collision(self, sprite, group):
    return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)
    
    
  def spawn_enemy(self):
    enemy = Enemy(self)
    self.all_enemy.add(enemy)
    
  def spawn_boss(self):
    boss = Boss(self)
    self.all_boss.add(boss)
    print('boss apparu')
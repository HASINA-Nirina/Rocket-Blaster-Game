import pygame

class SoundManager :
  
  def __init__(self):
    
    self.sounds = {
      'click': pygame.mixer.Sound('sounds/click.mp3'),
      'tir': pygame.mixer.Sound('sounds/tir.mp3'),
      'touch': pygame.mixer.Sound('sounds/touch.mp3'),
      'game_over': pygame.mixer.Sound('sounds/game_over.mp3'),     
    }
    
  def play(self, name):
    if name=="click": 
      self.sounds[name].play(loops=-1)
    else:
      self.sounds[name].play()
      
    
  def pause(self, name):
    self.sounds[name].stop()
    
    
  def sound_game_over(self):
    sound = pygame.mixer.Sound("sounds/game_over.mp3")
    sound.set_volume(1.0)  # max volume = 1.0 (entre 0.0 et 1.0)
    sound.play()
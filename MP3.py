import os
import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(os.path.join(os.path.dirname(__file__), "9.mp3"))
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

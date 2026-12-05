import pygame
from vec2 import vec2
class Wall:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def draw(self,screen):
        pygame.draw.line(screen,(255,255,255),(self.a.x,self.a.y),(self.b.x,self.b.y))
import pygame
from vec2 import vec2
class Player:
    def __init__(self, x, y):
        self.pos=vec2(x,y)
        self.dir = vec2(1,0)
        self.speed=0.02
    def draw(self,screen):
        pygame.draw.circle(screen,(255,0,0),(self.pos.x,self.pos.y),10)
    def move(self,val):
        self.pos=self.pos+self.dir*self.speed*val
    def left(self,dt):
        self.dir=self.dir.rotate(-0.001*dt)
    def right(self,dt):
        self.dir=self.dir.rotate(0.001*dt)
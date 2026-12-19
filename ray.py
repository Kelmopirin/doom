import pygame
from vec2 import vec2
from wall import Wall
import math
class Ray:
    def __init__(self,start,dir):
        self.start=start
        self.dir=dir
        self.end=None
        self.t=-1
    def intersect(self,wall):
        x1=self.start.x
        y1=self.start.y
        x2=self.start.x+self.dir.x
        y2=self.start.y+self.dir.y

        x3=wall.a.x
        y3=wall.a.y
        x4=wall.b.x
        y4=wall.b.y
        denominator=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
        if denominator == 0:
            return
        t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/denominator
        u=-((x1-x2)*(y1-y3)-(y1-y2)*(x1-x3))/denominator
        if t>0 and u>0 and u<1 and (t < self.t or self.t == -1):
            self.end=self.start+self.dir*t
            self.t=t
    def draw(self,screen):
        if self.end:
            pygame.draw.line(screen,(0,255,0),(self.start.x,self.start.y),(self.end.x,self.end.y))
    def draw_3d(self,screen,x,w):
        if self.t <= 0:
            return
        screen_height=400
        wall_height=min(screen_height,screen_height*64/self.t)
        top=(screen_height-wall_height)/2
        pygame.draw.rect(screen,(255,255,255),(x,top,w,wall_height))
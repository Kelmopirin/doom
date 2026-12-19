import pygame
from vec2 import vec2
from player import Player
from wall import Wall
from ray import Ray
import math

def main():
    WIDTH,HEIGTH=600,400
    screen=pygame.display.set_mode((WIDTH,HEIGTH))
    player=Player(WIDTH/2,HEIGTH/2)
    file = open("walls.txt","r")
    walls=[]
    for line in file:
        x1,y1,x2,y2=map(int,line.split())
        walls.append(Wall(vec2(x1,y1),vec2(x2,y2))) 
    clock=pygame.time.Clock()
    while True:
        dt=clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        keys=pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player.move(2*dt)
        if keys[pygame.K_s]:
            player.move(-2*dt)
        if keys[pygame.K_a]:
            player.left(dt)
        if keys[pygame.K_d]:
            player.right(dt)
        
        rays=[]
        ray_num=100
        fov=math.pi*2/3
        for i in range(-ray_num//2,ray_num//2+1):
            rays.append(Ray(player.pos,player.dir.rotate(i*fov/ray_num)))
        for ray in rays:
            for wall in walls:
                ray.intersect(wall)
        
        screen.fill((0,0,0))
        #player.draw(screen)
        #for wall in walls:
        #    wall.draw(screen)
        #for ray in rays:
        #    ray.draw(screen)
        for i in range(len(rays)):
            rays[i].draw_3d(screen,i*WIDTH/ray_num,WIDTH/ray_num)
        pygame.display.flip()
        

if __name__=="__main__":
    main()
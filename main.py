import pygame
from vec2 import vec2
from player import Player
from wall import Wall
from ray import Ray

def main():
    WIDTH,HEIGTH=600,400
    screen=pygame.display.set_mode((WIDTH,HEIGTH))
    player=Player(WIDTH/2,HEIGTH/2)
    wall=Wall(vec2(300,100),vec2(500,300))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        keys=pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player.move(1)
        if keys[pygame.K_s]:
            player.move(-1)
        if keys[pygame.K_a]:
            player.left()
        if keys[pygame.K_d]:
            player.right()
        
        rays=[]
        for i in range(-10,11):
            rays.append(Ray(player.pos,player.dir.rotate(i*0.07)))
        for ray in rays:
            ray.intersect(wall)
        
        screen.fill((0,0,0))
        player.draw(screen)
        wall.draw(screen)
        for ray in rays:
            ray.draw(screen)
        pygame.display.flip()

if __name__=="__main__":
    main()
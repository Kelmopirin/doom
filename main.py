import pygame
from vec2 import vec2
from player import Player
class Wall:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def draw(self,screen):
        pygame.draw.line(screen,(255,255,255),(self.a.x,self.a.y),(self.b.x,self.b.y))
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
        
        screen.fill((0,0,0))
        player.draw(screen)
        wall.draw(screen)
        pygame.display.flip()

if __name__=="__main__":
    main()
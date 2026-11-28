import pygame
from vec2 import vec2
class Player:
    def __init__(self, x, y):
        self.pos=vec2(x,y)
        self.dir = vec2(1,0)
        self.speed=0.02
    def draw(self,screen):
        pygame.draw.circle(screen,(255,0,0),(self.pos.x,self.pos.y),10)
    def move(self):
        self.pos=self.pos+self.dir*self.speed

def main():
    WIDTH,HEIGTH=600,400
    screen=pygame.display.set_mode((WIDTH,HEIGTH))
    player=Player(WIDTH/2,HEIGTH/2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        keys=pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player.move()
        
        screen.fill((0,0,0))
        player.draw(screen)
        pygame.display.flip()

if __name__=="__main__":
    main()
import pygame
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.dir = [1,0]

def main():
    WIDTH,HEIGTH=600,400
    screen=pygame.display.set_mode((WIDTH,HEIGTH))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        screen.fill((0,0,0))
        pygame.display.flip()

if __name__=="__main__":
    main()
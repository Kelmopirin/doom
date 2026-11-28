import pygame
class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.dir = [1,0]

def main():
    screen=pygame.display.set_mode()
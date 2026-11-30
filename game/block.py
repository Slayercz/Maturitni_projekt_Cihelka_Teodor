import pygame
import random
from settings import *

class Block(pygame.sprite.Sprite):#padání objektů an hráče
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('Maturitni_projekt_Cihelka_Teodor/game/obrazky/houba.png')
        self.image = pygame.transform.scale(self.image, (50,50))
        self.rect = self.image.get_rect()
        #center = od středu obrázku
        self.rect.centerx = random.randrange(25,475)

        self.rect.centery = 25


    def update(self):
        self.rect.y += 2
        if self.rect.centery > 750:
            self.kill()
        
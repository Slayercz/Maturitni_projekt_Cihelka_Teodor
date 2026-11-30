import pygame

class Player(pygame.sprite.Sprite):#vykresleni a umístění postavy
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('Maturitni_projekt_Cihelka_Teodor/game/obrazky/shovel_knight.png')
        self.image = pygame.transform.scale(self.image, (75,75))
        self.rect = self.image.get_rect()

        self.rect.centerx = 200

        self.rect.centery = 590



    def update(self):#základní pohyb hráče
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.centerx -= 1
            if self.rect.centerx < 10:
                self.rect.centerx += 1
        if keys[pygame.K_RIGHT]:
            self.rect.centerx += 1
            if self.rect.centerx > 490:
                self.rect.centerx -= 1
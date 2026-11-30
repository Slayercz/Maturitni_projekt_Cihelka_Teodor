import pygame
from block import Block
from player import Player
from settings import *

pygame.init() 

def game():
    pygame.init()
    display = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    background = pygame.image.load('Maturitni_projekt_Cihelka_Teodor/game/obrazky/background.png')
    background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

    scoretext = font.render("score", True, BLACK)
    scoretextrect = scoretext.get_rect(center=(250,580))
    scoretextrect = scoretextrect.inflate(20,20)
    pygame.draw.rect(display, WHITE, scoretextrect)
    display.blit(scoretext, scoretextrect)
    pygame.display.flip()


    running = True

    block = Block()
    block_group = pygame.sprite.Group()
    block_group.add(block)

    player = Player()
    player_group = pygame.sprite.Group()
    player_group.add(player)

    GENERATE_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(GENERATE_EVENT, 2000)


    while running: #cyklus samotné hry

        clock.tick(80)   
        display.blit(background,(0,0))
        if pygame.sprite.groupcollide(player_group, block_group, False, False):
            running = False
        for event in pygame.event.get():

            if event.type == pygame.QUIT: 
                running = False

            if event.type == GENERATE_EVENT:
                block = Block()
                block_group.add(block)
        

        player_group.draw(display)
        player_group.update()        
        block_group.draw(display)
        block_group.update()    
        pygame.display.update()
import pygame
from constants import BG_FRAMES, WIN, FONT, FRAME_COUNT, WIDTH, HEIGHT,FPS
from Player import Player
import time
from controller import player_controller
pygame.init()
HEALTH_ENEMY = 5
ENEMY_WIDTH, ENEMY_HEIGHT = 125, 125
PLAYER_VELOCITY = 6
SPRITE_ENEMY = pygame.image.load('./img/Enemy1.png')
SPRITE_ENEMY = pygame.transform.scale(SPRITE_ENEMY, (ENEMY_WIDTH, ENEMY_HEIGHT))

class Enemy(Player):
    def __init__(self):
        super().__init__()
        self.image = SPRITE_ENEMY
        self.health = HEALTH_ENEMY
        self.rect.x = (WIDTH - ENEMY_WIDTH)//2
        self.rect.y = (HEIGHT - ENEMY_HEIGHT)//2-100

def draw(enemy1, player, elapsed_time, frame_index):
    WIN.blit(BG_FRAMES[frame_index], (0, 0))
    WIN.blit(player.image, player.rect)
    health_text = FONT.render(f'HP: {player.health}', True, 'red')
    WIN.blit(health_text, (15, 15))
    time_text = FONT.render(f'Time: {int(elapsed_time)}s', True, 'white')
    WIN.blit(time_text, (WIDTH - 15 - time_text.get_width(), 15))

    WIN.blit(enemy1.image, enemy1.rect)
    pygame.display.flip()



def next_stage_function(player,elapsed_time, frame_index):

    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            pygame.quit()
            return False
    enemy1 = Enemy()

    keys = pygame.key.get_pressed()
    player_controller(player=player, keys=keys)
    draw(enemy1, player, elapsed_time, frame_index)

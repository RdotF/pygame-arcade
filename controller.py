import pygame
from constants import PLAYER_VELOCITY, HEIGHT, WIDTH, PLAYER_HEIGHT,PLAYER_WIDTH

def player_controller(player, keys):
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player.rect.x > 0:
        player.rect.x -= PLAYER_VELOCITY
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player.rect.x < WIDTH - PLAYER_WIDTH:
        player.rect.x += PLAYER_VELOCITY
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and player.rect.y > 0:
        player.rect.y -= PLAYER_VELOCITY
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and player.rect.y < HEIGHT - PLAYER_HEIGHT:
        player.rect.y += PLAYER_VELOCITY

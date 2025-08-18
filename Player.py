from constants import HEALTH, PLAYER_WIDTH, PLAYER_HEIGHT, SPRITE, HEIGHT, WIDTH
import pygame
import random

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = SPRITE
        self.rect  = self.image.get_rect()
        self.health = HEALTH
        self.rect.x = random.randrange(100, WIDTH - PLAYER_WIDTH)
        self.rect.y = HEIGHT - PLAYER_HEIGHT
        self.can_shoot = False  # Initialize the shooting ability